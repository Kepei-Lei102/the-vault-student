#!/usr/bin/env python3
"""concurrency-lab.py — Reproducible experiments for [[Concurrency]].

Reproduces and measures five core concurrency phenomena on real CPython:
  1. Lost-update & check-then-act race conditions, then fixed with a mutex
  2. Deadlock from opposing lock orders, then eliminated by canonical lock ordering
  3. The CPython GIL: sequential vs threading vs multiprocessing on CPU-bound work
  4. I/O-bound concurrency: sequential vs threading (GIL released during I/O wait)
  5. asyncio cooperative scheduling on one thread — and how one blocking call freezes everyone
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import os
import platform
import sys
import threading
import time


# --- 1. Race conditions (lost update + check-then-act) & mutex fix ---------

def exp_race_and_mutex() -> dict:
    # 1a. Check-then-act (TOCTOU) bank withdrawal: 8 threads try to withdraw 100 from balance 100
    balance = 100
    successes = 0
    barrier = threading.Barrier(8)

    def withdraw_unsafe():
        nonlocal balance, successes
        barrier.wait()
        if balance >= 100:
            time.sleep(0.005)  # simulates I/O or OS preemption between check and update
            balance -= 100
            successes += 1

    ts = [threading.Thread(target=withdraw_unsafe) for _ in range(8)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    unsafe_withdraw = (successes, balance)

    # Fixed with a mutex
    balance_safe = 100
    successes_safe = 0
    lock = threading.Lock()
    barrier2 = threading.Barrier(8)

    def withdraw_safe():
        nonlocal balance_safe, successes_safe
        barrier2.wait()
        with lock:
            if balance_safe >= 100:
                time.sleep(0.005)
                balance_safe -= 100
                successes_safe += 1

    ts = [threading.Thread(target=withdraw_safe) for _ in range(8)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    safe_withdraw = (successes_safe, balance_safe)

    # 1b. Read-modify-write lost updates: 4 threads x 25,000 increments = 100,000 expected
    n_threads, per_thread = 4, 25_000
    counter_unsafe = 0

    def inc_unsafe():
        nonlocal counter_unsafe
        for _ in range(per_thread):
            val = counter_unsafe
            time.sleep(0)  # yields GIL between LOAD and STORE, exposing the non-atomic gap
            counter_unsafe = val + 1

    t0 = time.perf_counter()
    ts = [threading.Thread(target=inc_unsafe) for _ in range(n_threads)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    t_unsafe = time.perf_counter() - t0

    counter_safe = 0
    c_lock = threading.Lock()

    def inc_safe():
        nonlocal counter_safe
        for _ in range(per_thread):
            with c_lock:
                val = counter_safe
                time.sleep(0)
                counter_safe = val + 1

    t0 = time.perf_counter()
    ts = [threading.Thread(target=inc_safe) for _ in range(n_threads)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    t_safe = time.perf_counter() - t0

    return {
        "expected": n_threads * per_thread,
        "unsafe_withdraw_ok": unsafe_withdraw[0],
        "unsafe_withdraw_bal": unsafe_withdraw[1],
        "safe_withdraw_ok": safe_withdraw[0],
        "safe_withdraw_bal": safe_withdraw[1],
        "counter_unsafe": counter_unsafe,
        "counter_lost": n_threads * per_thread - counter_unsafe,
        "t_unsafe_ms": round(t_unsafe * 1000, 1),
        "counter_safe": counter_safe,
        "t_safe_ms": round(t_safe * 1000, 1),
    }


# --- 2. Deadlock & canonical lock ordering ---------------------------------

class Account:
    def __init__(self, aid: int, balance: int):
        self.id = aid
        self.balance = balance
        self.lock = threading.Lock()


def exp_deadlock_and_fix() -> dict:
    a, b = Account(1, 1000), Account(2, 1000)
    both_held = threading.Barrier(2)
    timed_out = []

    def transfer_unsafe(src: Account, dst: Account, amount: int):
        with src.lock:
            both_held.wait()  # Thread 1 holds A, Thread 2 holds B
            got_second = dst.lock.acquire(timeout=0.25)
            if not got_second:
                timed_out.append((src.id, dst.id))
                return
            try:
                src.balance -= amount
                dst.balance += amount
            finally:
                dst.lock.release()

    t1 = threading.Thread(target=transfer_unsafe, args=(a, b, 10))
    t2 = threading.Thread(target=transfer_unsafe, args=(b, a, 10))
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    # Fixed: canonical lock ordering breaks Coffman's Circular Wait condition
    a2, b2 = Account(1, 1000), Account(2, 1000)

    def transfer_ordered(src: Account, dst: Account, amount: int):
        first, second = (src, dst) if src.id < dst.id else (dst, src)
        with first.lock:
            with second.lock:
                src.balance -= amount
                dst.balance += amount

    def hammer(src: Account, dst: Account, reps: int):
        for _ in range(reps):
            transfer_ordered(src, dst, 1)

    t0 = time.perf_counter()
    t1 = threading.Thread(target=hammer, args=(a2, b2, 2000))
    t2 = threading.Thread(target=hammer, args=(b2, a2, 2000))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    t_ordered_ms = round((time.perf_counter() - t0) * 1000, 1)

    return {
        "deadlock_blocked_threads": len(timed_out),
        "ordered_transfers": 4000,
        "ordered_total_balance": a2.balance + b2.balance,
        "ordered_a": a2.balance,
        "ordered_b": b2.balance,
        "ordered_ms": t_ordered_ms,
    }


# --- 3. The CPython GIL: CPU-bound vs I/O-bound ----------------------------

def _cpu_chunk(n: int) -> int:
    total = 0
    for i in range(n):
        total += (i * i) % 97
    return total


def exp_gil_cpu_and_io() -> dict:
    workers = 4
    chunk = 8_000_000
    _cpu_chunk(3_000_000)  # warm up CPU clock & adaptive bytecode interpreter

    # 3a. CPU-bound: 1 thread vs 4 threads vs 4 processes
    t0 = time.perf_counter()
    seq_res = sum(_cpu_chunk(chunk) for _ in range(workers))
    t_cpu_seq = time.perf_counter() - t0

    t0 = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        thr_res = sum(ex.map(_cpu_chunk, [chunk] * workers))
    t_cpu_thr = time.perf_counter() - t0

    t0 = time.perf_counter()
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        proc_res = sum(ex.map(_cpu_chunk, [chunk] * workers))
    t_cpu_proc = time.perf_counter() - t0
    assert seq_res == thr_res == proc_res

    # 3b. I/O-bound: 20 simulated 100 ms waits (GIL released during wait)
    n_io, delay = 20, 0.10

    t0 = time.perf_counter()
    for _ in range(n_io):
        time.sleep(delay)
    t_io_seq = time.perf_counter() - t0

    t0 = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=n_io) as ex:
        list(ex.map(lambda _: time.sleep(delay), range(n_io)))
    t_io_thr = time.perf_counter() - t0

    return {
        "workers": workers,
        "chunk": chunk,
        "cpu_seq_s": round(t_cpu_seq, 3),
        "cpu_thr_s": round(t_cpu_thr, 3),
        "cpu_proc_s": round(t_cpu_proc, 3),
        "cpu_thr_speedup": round(t_cpu_seq / t_cpu_thr, 2),
        "cpu_proc_speedup": round(t_cpu_seq / t_cpu_proc, 2),
        "io_tasks": n_io,
        "io_delay_ms": int(delay * 1000),
        "io_seq_s": round(t_io_seq, 3),
        "io_thr_s": round(t_io_thr, 3),
        "io_thr_speedup": round(t_io_seq / t_io_thr, 1),
    }


# --- 4. asyncio cooperative scheduling & the blocking-call trap ------------

def exp_asyncio() -> dict:
    n_tasks = 200
    delay = 0.10

    async def io_task(i: int) -> int:
        await asyncio.sleep(delay)
        return i

    async def run_clean():
        t0 = time.perf_counter()
        res = await asyncio.gather(*(io_task(i) for i in range(n_tasks)))
        return len(res), time.perf_counter() - t0

    async def bad_blocker():
        time.sleep(0.35)  # synchronous block inside event loop!
        return -1

    async def run_blocked():
        t0 = time.perf_counter()
        res = await asyncio.gather(bad_blocker(), *(io_task(i) for i in range(n_tasks)))
        return len(res), time.perf_counter() - t0

    cnt_clean, t_clean = asyncio.run(run_clean())
    cnt_blk, t_blk = asyncio.run(run_blocked())

    return {
        "tasks": n_tasks,
        "delay_ms": int(delay * 1000),
        "theoretical_seq_s": round(n_tasks * delay, 1),
        "async_clean_s": round(t_clean, 3),
        "async_blocked_s": round(t_blk, 3),
        "completed_clean": cnt_clean,
        "completed_blocked": cnt_blk,
    }


def main():
    print(f"Environment: Python {platform.python_version()} | {platform.machine()} | {os.cpu_count()} logical CPUs")
    print("1) Race & Mutex:", exp_race_and_mutex())
    print("2) Deadlock & Ordering:", exp_deadlock_and_fix())
    print("3) GIL (CPU vs I/O):", exp_gil_cpu_and_io())
    print("4) asyncio:", exp_asyncio())


if __name__ == "__main__":
    main()
