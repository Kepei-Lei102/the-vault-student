"""Version Control: every claim in the card, run for real.

    python3 version-control-lab.py        # runs every part, writes version-control-results.json

Each part builds throwaway repositories in a temporary directory and checks
itself against the real git installed on this machine.

A. What git stores. A tiny object store written from scratch (hashlib + zlib,
   about forty lines) writes blobs, trees and commits into a fresh repository.
   Real git must then read them (fsck, log, show), and the same three commits
   made by real git must get the same IDs, byte for byte.
B. Snapshots cost almost nothing. 50 files, 100 commits, each changing one
   file: objects stored versus a folder of full copies.
C. Change the past and every ID after it changes (the hash chain).
D. Three-way merge. A from-scratch diff3 (base, ours, theirs) against
   `git merge-file` on 400 random edits, plus the two demonstration merges the
   card quotes, run through a real `git merge`.
E. Bisect. Histories of 16 to 4096 commits with one bad commit hidden at a
   random place; `git bisect run` finds it; steps counted against log2 n.
F. A branch is a file holding one hash.
"""
import difflib
import hashlib
import json
import math
import os
import random
import shutil
import subprocess
import tempfile
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
TMP = None                            # a temporary directory, made when the lab runs
WHO = "Lin Wei <lin@example.com>"     # an invented student; no real name goes into this lab
ENV = {**os.environ,
       "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1",
       "GIT_AUTHOR_NAME": "Lin Wei", "GIT_AUTHOR_EMAIL": "lin@example.com",
       "GIT_COMMITTER_NAME": "Lin Wei", "GIT_COMMITTER_EMAIL": "lin@example.com",
       "GIT_AUTHOR_DATE": "1790000000 +0800", "GIT_COMMITTER_DATE": "1790000000 +0800"}   # fixed, so every run gives the same IDs


def git(repo, *args, env=None, check=True, inp=None):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True,
                       env=env or ENV, input=inp)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout


def new_repo(name):
    d = TMP / name
    d.mkdir()
    git(d, "init", "-q", "-b", "main")
    return d


# ---------- A. the object store, from scratch ----------
def object_id(kind, data):
    """git's name for any object: SHA-1 of a short header, a zero byte, then the bytes."""
    return hashlib.sha1(f"{kind} {len(data)}".encode() + b"\0" + data).hexdigest()


class Store:
    """Writes loose objects exactly where git looks for them: .git/objects/ab/cdef..."""

    def __init__(self, repo=None):
        self.root = Path(repo) / ".git" / "objects" if repo else None   # no repo: compute the names only
        self.objects = {}

    def put(self, kind, data):
        oid = object_id(kind, data)
        self.objects[oid] = (kind, data)
        if self.root is None:
            return oid
        path = self.root / oid[:2] / oid[2:]
        if not path.exists():                                # same content, same name: stored once
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(zlib.compress(f"{kind} {len(data)}".encode() + b"\0" + data))
        return oid

    def blob(self, text):
        return self.put("blob", text.encode())

    def tree(self, entries):
        """entries: {name: blob id} for files, {name: (tree id,)} for folders."""
        def key(n):                                          # git sorts a folder as if its name ended in "/"
            return n + "/" if isinstance(entries[n], tuple) else n
        body = b""
        for name in sorted(entries, key=key):
            v = entries[name]
            mode, oid = ("40000", v[0]) if isinstance(v, tuple) else ("100644", v)
            body += f"{mode} {name}".encode() + b"\0" + bytes.fromhex(oid)
        return self.put("tree", body)

    def commit(self, tree, parents, message, when):
        lines = [f"tree {tree}"] + [f"parent {p}" for p in parents]
        lines += [f"author {WHO} {when} +0800", f"committer {WHO} {when} +0800", "", message]
        return self.put("commit", ("\n".join(lines) + "\n").encode())


# the lab report, in three commits
DRAFTS = [
    ({"report.md": "# Pendulum lab\n\nMethod: time 10 swings.\n",
      "data.csv": "length_cm,period_s\n"}, "First draft", 1790000000),
    ({"report.md": "# Pendulum lab\n\nMethod: time 10 swings.\n\nResults: see data.csv\n",
      "data.csv": "length_cm,period_s\n20,0.90\n40,1.27\n60,1.55\n"}, "Add the measurements", 1790003600),
    ({"report.md": "# Pendulum lab\n\nMethod: time 10 swings, divide by 10.\n\nResults: see data.csv\n",
      "data.csv": "length_cm,period_s\n20,0.90\n40,1.27\n60,1.55\n"}, "Explain the period", 1790007200),
]


def part_a():
    ours = new_repo("a-ours")
    st = Store(ours)
    ids, parent = [], []
    for files, msg, when in DRAFTS:
        blobs = {n: st.blob(t) for n, t in files.items()}
        tree = st.tree({**blobs, "figures": (st.tree({"setup.txt": st.blob("bob on a string\n")}),)})
        c = st.commit(tree, parent, msg, when)
        ids.append(c); parent = [c]
    (ours / ".git" / "refs" / "heads" / "main").write_text(ids[-1] + "\n")
    fsck = subprocess.run(["git", "-C", str(ours), "fsck", "--full", "--strict"], capture_output=True, text=True, env=ENV)
    log = git(ours, "log", "--format=%h %s")
    shown = git(ours, "show", "HEAD:report.md")

    # the same three commits, made by real git
    real = new_repo("a-real")
    real_ids = []
    for files, msg, when in DRAFTS:
        for n, t in files.items():
            (real / n).write_text(t)
        (real / "figures").mkdir(exist_ok=True)
        (real / "figures" / "setup.txt").write_text("bob on a string\n")
        git(real, "add", "-A")
        e = {**ENV, "GIT_AUTHOR_DATE": f"{when} +0800", "GIT_COMMITTER_DATE": f"{when} +0800"}
        git(real, "commit", "-q", "-m", msg, env=e)
        real_ids.append(git(real, "rev-parse", "HEAD").strip())
    hello = git(real, "hash-object", "--stdin", inp="hello\n").strip()
    raw_commit = git(real, "cat-file", "-p", real_ids[1])
    raw_tree = git(real, "cat-file", "-p", real_ids[1] + "^{tree}")
    return {"fsck_returncode": fsck.returncode, "fsck_output": (fsck.stdout + fsck.stderr).strip(),
            "log": log.strip().splitlines(), "show_report": shown,
            "ours": ids, "git": real_ids, "identical": ids == real_ids,
            "hello_ours": object_id("blob", b"hello\n"), "hello_git": hello,
            "cat_commit": raw_commit, "cat_tree": raw_tree}


# ---------- B. snapshots cost almost nothing ----------
def part_b(n_files=50, n_commits=100, seed=2):
    rng = random.Random(seed)
    repo = new_repo("b-dedup")
    st = Store(repo)
    files = {f"file{i:02d}.txt": f"file {i}\n" + "a line of the lab report\n" * 40 for i in range(n_files)}
    parent, blobs_written, copy_bytes = [], set(), 0
    for c in range(n_commits):                               # commit 0 is the first snapshot; each later one edits one file
        k = rng.choice(sorted(files)) if c else "file00.txt"
        if c:
            files[k] += f"edit {c}\n"
        blob_ids = {n: st.blob(t) for n, t in files.items()}
        copy_bytes += sum(len(t.encode()) for t in files.values())
        blobs_written |= set(blob_ids.values())
        parent = [st.commit(st.tree(blob_ids), parent, f"edit {k}" if c else "first snapshot", 1790000000 + 60 * c)]
    (repo / ".git" / "refs" / "heads" / "main").write_text(parent[0] + "\n")
    count = git(repo, "count-objects", "-v")
    loose = int([l for l in count.splitlines() if l.startswith("count:")][0].split()[1])
    size_one_file = len(files["file00.txt"].encode())
    store_bytes = sum(f.stat().st_size for f in (repo / ".git" / "objects").rglob("*") if f.is_file())
    git(repo, "fsck", "--full")
    git(repo, "gc", "-q", "--aggressive")                    # pack the loose objects; packs store near-copies as deltas
    packed = sum(f.stat().st_size for f in (repo / ".git" / "objects" / "pack").glob("*.pack"))
    return {"bytes_packed": packed, "files": n_files, "commits": n_commits, "full_copies": n_files * n_commits,
            "blobs": len(blobs_written), "objects": loose,
            "objects_expected": len(blobs_written) + 2 * n_commits,
            "bytes_one_file": size_one_file, "bytes_full_copies": copy_bytes, "bytes_objects": store_bytes}


# ---------- C. the hash chain ----------
def part_c(n=10):
    st = Store(new_repo("c-chain"))
    tree = st.tree({"report.md": st.blob("# Pendulum lab\n")})

    def chain(first_message):
        ids, parent = [], []
        for i in range(n):
            c = st.commit(tree, parent, first_message if i == 0 else f"step {i}", 1790000000 + i)
            ids.append(c); parent = [c]
        return ids
    a, b = chain("First draft"), chain("First draft.")       # one full stop added to the oldest message
    return {"commits": n, "changed": sum(x != y for x, y in zip(a, b)),
            "last_before": a[-1][:12], "last_after": b[-1][:12]}


# ---------- D. three-way merge ----------
def matches(a, b):
    """Map index in a -> index in b for lines a longest-match alignment pairs up."""
    m = {}
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            m[blk.a + k] = blk.b + k
    return m


def merge3(base, ours, theirs):
    """diff3: walk the base; where a base line survives unchanged on both sides, copy it.
    Between two such lines is a chunk. Changed on one side only: take that side.
    Same change on both: take it. Different changes: conflict."""
    mo, mt = matches(base, ours), matches(base, theirs)
    out, conflicts = [], 0
    i = io = it = 0
    while True:
        j = next((j for j in range(i, len(base)) if j in mo and j in mt and mo[j] >= io and mt[j] >= it), None)
        if j == i and mo[j] == io and mt[j] == it:            # stable: unchanged everywhere
            out.append(base[i]); i, io, it = i + 1, io + 1, it + 1
            continue
        jb, jo, jt = (len(base), len(ours), len(theirs)) if j is None else (j, mo[j], mt[j])
        b, o, t = base[i:jb], ours[io:jo], theirs[it:jt]
        if o == b:
            out += t
        elif t == b or o == t:
            out += o
        else:
            conflicts += 1
            out += ["<<<<<<< ours"] + o + ["======="] + t + [">>>>>>> theirs"]
        if j is None:
            return out, conflicts
        i, io, it = jb, jo, jt


def git_merge_file(base, ours, theirs):
    d = TMP / "d-mf"
    d.mkdir(exist_ok=True)
    for n, x in (("base", base), ("ours", ours), ("theirs", theirs)):
        (d / n).write_text("".join(l + "\n" for l in x))
    r = subprocess.run(["git", "merge-file", "-p", "-L", "ours", "-L", "base", "-L", "theirs",
                        str(d / "ours"), str(d / "base"), str(d / "theirs")],
                       capture_output=True, text=True, env=ENV)
    return r.stdout.splitlines(), r.returncode            # returncode = number of conflicts


def edit(lines, rng, tag):
    x = list(lines)
    for _ in range(rng.randint(1, 3)):
        op, p = rng.choice("rid"), rng.randrange(len(x) + 1)
        if op == "r" and p < len(x):
            x[p] = f"{x[p]} ({tag} {rng.randint(0, 999)})"
        elif op == "i":
            x.insert(p, f"{tag} new {rng.randint(0, 999)}")
        elif op == "d" and p < len(x) and len(x) > 3:
            del x[p]
    return x


def part_d(trials=400, seed=7):
    rng = random.Random(seed)
    agree_clean = agree_flag = clean = 0
    disagreements = []
    for n in range(trials):
        base = [f"line {k}" for k in range(rng.randint(8, 20))]
        ours, theirs = edit(base, rng, "A"), edit(base, rng, "B")
        mine, c_mine = merge3(base, ours, theirs)
        gits, c_git = git_merge_file(base, ours, theirs)
        same_flag = (c_mine > 0) == (c_git > 0)
        agree_flag += same_flag
        if c_mine == 0 and c_git == 0:
            clean += 1
            agree_clean += mine == gits
        if not same_flag or (c_mine == 0 and c_git == 0 and mine != gits):
            disagreements.append({"base": base, "ours": ours, "theirs": theirs, "mine": mine, "git": gits})

    # the card's two demonstrations, through a real `git merge`
    def demo(name, partner_report):
        repo = new_repo(name)
        base = "# Pendulum lab\n\nMethod: time 10 swings.\n\nResult: T = 1.27 s at 40 cm.\n\nConclusion: T grows with length.\n"
        (repo / "report.md").write_text(base); git(repo, "add", "."); git(repo, "commit", "-qm", "Draft")
        git(repo, "switch", "-qc", "partner")
        (repo / "report.md").write_text(partner_report); git(repo, "commit", "-qam", "Partner's edit")
        git(repo, "switch", "-q", "main")
        (repo / "report.md").write_text(base.replace("time 10 swings.", "time 10 swings, divide by 10.")
                                        .replace("1.27 s", "1.27 s (+/- 0.02 s)"))
        git(repo, "commit", "-qam", "My edit")
        r = subprocess.run(["git", "-C", str(repo), "merge", "-m", "Merge partner", "partner"],
                           capture_output=True, text=True, env=ENV)
        return {"returncode": r.returncode, "output": (r.stdout + r.stderr).strip(),
                "file": (repo / "report.md").read_text()}

    clean_demo = demo("d-clean", "# Pendulum lab\n\nMethod: time 10 swings.\n\nResult: T = 1.27 s at 40 cm.\n\n"
                                 "Conclusion: T grows like the square root of length.\n")
    conflict_demo = demo("d-conflict", "# Pendulum lab\n\nMethod: time 10 swings.\n\nResult: T = 1.29 s at 40 cm.\n\n"
                                       "Conclusion: T grows with length.\n")
    return {"trials": trials, "agree_on_conflict": agree_flag, "both_clean": clean,
            "agree_clean_output": agree_clean, "disagreements": disagreements[:5],
            "n_disagreements": len(disagreements), "clean_demo": clean_demo, "conflict_demo": conflict_demo}


# ---------- E. bisect ----------
def history(n, bad, rep):
    """n commits made with fast-import; from commit `bad` on, the file says broken."""
    repo = new_repo(f"e-{n}-{rep}")
    s = []
    for i in range(n):
        body = f"result = {'broken' if i >= bad else 'ok'}\ncommit {i}\n"
        s.append(f"commit refs/heads/main\nmark :{i + 1}\ncommitter {WHO} {1790000000 + i} +0800\n"
                 f"data {len(f'c{i}')}\nc{i}\n" + (f"from :{i}\n" if i else "") +
                 f"M 100644 inline app.txt\ndata {len(body)}\n{body}\n")
    git(repo, "fast-import", "--quiet", inp="".join(s))
    git(repo, "checkout", "-q", "main")
    return repo


def part_e(sizes=(16, 64, 256, 1024, 4096), reps=6, seed=11):
    rng = random.Random(seed)
    rows, rows_log = [], []
    for n in sizes:
        steps = []
        for rep in range(reps):
            bad = rng.randrange(1, n)
            repo = history(n, bad, rep)
            first = git(repo, "rev-list", "--max-parents=0", "HEAD").strip()
            git(repo, "bisect", "start", "HEAD", first)
            out = git(repo, "bisect", "run", "sh", "-c", "grep -q 'result = ok' app.txt")
            found = [l for l in out.splitlines() if "is the first bad commit" in l][0].split()[0]
            msg = git(repo, "log", "-1", "--format=%s", found).strip()
            steps.append(out.count("running"))
            if n == 1024 and not rows_log:
                rows_log.append({"bad": bad, "log": [l for l in git(repo, "bisect", "log").splitlines()
                                                     if l.startswith("# good") or l.startswith("# bad")
                                                     or l.startswith("# first bad")]})
            assert msg == f"c{bad}", (msg, bad)
        rows.append({"commits": n, "steps": steps, "max_steps": max(steps), "log2": math.log2(n)})
    return {"rows": rows, "example": rows_log[0]}


# ---------- F. a branch is a file ----------
def part_f():
    repo = new_repo("f-branch")
    (repo / "a.txt").write_text("a\n"); git(repo, "add", "."); git(repo, "commit", "-qm", "one")
    git(repo, "branch", "experiment")
    ref = repo / ".git" / "refs" / "heads" / "experiment"
    return {"ref_bytes": ref.stat().st_size, "ref_text": ref.read_text().strip(),
            "head": (repo / ".git" / "HEAD").read_text().strip()}


if __name__ == "__main__":
    TMP = Path(tempfile.mkdtemp(prefix="vc-lab-"))
    R = {"git_version": subprocess.run(["git", "--version"], capture_output=True, text=True).stdout.strip()}
    R["A"] = part_a(); R["B"] = part_b(); R["C"] = part_c(); R["D"] = part_d(); R["E"] = part_e(); R["F"] = part_f()
    (HERE / "version-control-results.json").write_text(json.dumps(R, indent=1, ensure_ascii=False))
    a = R["A"]
    print(R["git_version"])
    print(f"A  from-scratch store: fsck rc {a['fsck_returncode']}; ids identical to real git: {a['identical']}")
    print(f"   blob 'hello\\n': ours {a['hello_ours']}, git {a['hello_git']}")
    print("   log:", a["log"])
    b = R["B"]
    print(f"B  {b['files']} files x {b['commits']} commits: {b['full_copies']} full copies vs {b['blobs']} blobs; "
          f"{b['objects']} objects on disk (blobs + trees + commits = {b['objects_expected']}); "
          f"{b['bytes_full_copies'] / 1e6:.2f} MB of copies vs {b['bytes_objects'] / 1e3:.0f} kB of objects, "
          f"{b['bytes_packed'] / 1e3:.0f} kB packed")
    c = R["C"]
    print(f"C  one full stop in the oldest message changes {c['changed']} of {c['commits']} commit ids")
    d = R["D"]
    print(f"D  merge3 vs git merge-file over {d['trials']}: conflict verdict agrees {d['agree_on_conflict']}; "
          f"both clean {d['both_clean']}, identical output {d['agree_clean_output']}; disagreements {d['n_disagreements']}")
    print("   clean demo rc", d["clean_demo"]["returncode"], "| conflict demo rc", d["conflict_demo"]["returncode"])
    print("E  example run:", R["E"]["example"])
    for row in R["E"]["rows"]:
        print(f"E  {row['commits']:5d} commits: steps {row['steps']}  log2 = {row['log2']:.0f}")
    print("F ", R["F"])
    shutil.rmtree(TMP)
