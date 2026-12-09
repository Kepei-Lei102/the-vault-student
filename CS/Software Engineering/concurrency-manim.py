# Animation stack: Manim (the vault's standard).
# Render:  manim -qk concurrency-manim.py RaceVsMutex
# then copy the MP4 beside the card and delete media/ and __pycache__/.
"""Concurrency — why x = x + 1 loses updates, and how a mutex stops it.

Left half:  Unprotected interleaving (LOAD -> ADD -> OS preempt -> stale LOAD -> overwrite)
Right half: Protected by threading.Lock (critical section serialises access, x = 2)
"""

from manim import *

BG = "#1e1e1e"
GREY = ManimColor("#888888")
BLUE = ManimColor("#2563eb")
PURPLE = ManimColor("#7c3aed")
GREEN = ManimColor("#059669")
RED = ManimColor("#dc2626")
AMBER = ManimColor("#f59e0b")
TXT = ManimColor("#e2e8f0")
SUB = ManimColor("#94a3b8")
FONT, MONO = "Helvetica Neue", "Menlo"


def T(s: str, size: int = 20, color=TXT, font: str = FONT, weight=NORMAL):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


class RaceVsMutex(Scene):
    def construct(self):
        self.camera.background_color = BG

        title = T("One Line of Code, Three Machine Steps: Race vs Mutex", 26, TXT, weight=BOLD).to_edge(UP, buff=0.28)
        divider = DashedLine(UP * 3.1, DOWN * 3.5, color=GREY, stroke_opacity=0.35, stroke_width=2)
        self.play(FadeIn(title), Create(divider), run_time=0.6)

        # ---- LEFT HALF: RACE CONDITION ----
        lx = -3.45
        l_hdr = T("No Lock — Race Condition", 21, RED, weight=BOLD).move_to([lx, 2.75, 0])

        # Shared RAM cell left
        l_ram_box = RoundedRectangle(width=3.8, height=0.95, corner_radius=0.14, color=GREY, fill_color=GREY, fill_opacity=0.12, stroke_width=2).move_to([lx, 1.75, 0])
        l_ram_lbl = T("SHARED RAM", 12, SUB, MONO).move_to([lx, 2.02, 0])
        l_ram_val = T("x = 0", 24, TXT, MONO, BOLD).move_to([lx, 1.58, 0])

        # Thread A & Thread B cards left
        la_x, lb_x = lx - 1.65, lx + 1.65
        la_box = RoundedRectangle(width=2.85, height=2.25, corner_radius=0.14, color=BLUE, fill_color=BLUE, fill_opacity=0.12, stroke_width=2).move_to([la_x, -0.35, 0])
        la_hdr = T("Thread A", 17, BLUE, weight=BOLD).move_to([la_x, 0.50, 0])
        la_reg = T("reg_A = ?", 17, SUB, MONO).move_to([la_x, -0.10, 0])
        la_act = T("idle", 14, SUB, MONO).move_to([la_x, -0.95, 0])

        lb_box = RoundedRectangle(width=2.85, height=2.25, corner_radius=0.14, color=PURPLE, fill_color=PURPLE, fill_opacity=0.12, stroke_width=2).move_to([lb_x, -0.35, 0])
        lb_hdr = T("Thread B", 17, PURPLE, weight=BOLD).move_to([lb_x, 0.50, 0])
        lb_reg = T("reg_B = ?", 17, SUB, MONO).move_to([lb_x, -0.10, 0])
        lb_act = T("idle", 14, SUB, MONO).move_to([lb_x, -0.95, 0])

        self.play(
            FadeIn(l_hdr),
            FadeIn(l_ram_box, l_ram_lbl, l_ram_val),
            FadeIn(la_box, la_hdr, la_reg, la_act),
            FadeIn(lb_box, lb_hdr, lb_reg, lb_act),
            run_time=0.8,
        )

        # Step 1: Thread A LOAD 0
        new_la_act = T("1. LOAD x -> 0", 14, BLUE, MONO, BOLD).move_to(la_act)
        pkt_a0 = T("0", 20, BLUE, MONO, BOLD).move_to(l_ram_val)
        self.play(Transform(la_act, new_la_act), pkt_a0.animate.move_to([la_x, -0.10, 0]), run_time=0.8)
        self.play(FadeOut(pkt_a0), Transform(la_reg, T("reg_A = 0", 17, TXT, MONO, BOLD).move_to(la_reg)), run_time=0.35)

        # Step 2: Thread A ADD 1 -> 1
        self.play(
            Transform(la_act, T("2. ADD 1 -> 1", 14, BLUE, MONO, BOLD).move_to(la_act)),
            Transform(la_reg, T("reg_A = 1", 17, BLUE, MONO, BOLD).move_to(la_reg)),
            run_time=0.7,
        )

        # Step 3: OS Preempts Thread A!
        preempt_bg = RoundedRectangle(width=2.3, height=0.42, corner_radius=0.08, color=AMBER, fill_color=AMBER, fill_opacity=0.22, stroke_width=1.8).move_to([la_x, -1.78, 0])
        preempt_txt = T("OS PREEMPTS A!", 13, AMBER, MONO, BOLD).move_to(preempt_bg)
        self.play(FadeIn(preempt_bg, preempt_txt), la_box.animate.set_stroke(AMBER, opacity=0.7), run_time=0.6)
        self.wait(0.35)

        # Step 4: Thread B LOAD stale 0 -> ADD 1 -> STORE 1
        pkt_b0 = T("0", 20, PURPLE, MONO, BOLD).move_to(l_ram_val)
        self.play(
            Transform(lb_act, T("1. LOAD x -> 0 (stale!)", 13, PURPLE, MONO, BOLD).move_to(lb_act)),
            pkt_b0.animate.move_to([lb_x, -0.10, 0]),
            run_time=0.8,
        )
        self.play(FadeOut(pkt_b0), Transform(lb_reg, T("reg_B = 0", 17, TXT, MONO, BOLD).move_to(lb_reg)), run_time=0.3)

        self.play(
            Transform(lb_act, T("2. ADD 1 -> 1", 14, PURPLE, MONO, BOLD).move_to(lb_act)),
            Transform(lb_reg, T("reg_B = 1", 17, PURPLE, MONO, BOLD).move_to(lb_reg)),
            run_time=0.6,
        )

        pkt_b1 = T("1", 20, PURPLE, MONO, BOLD).move_to(lb_reg)
        self.play(
            Transform(lb_act, T("3. STORE x = 1", 14, PURPLE, MONO, BOLD).move_to(lb_act)),
            pkt_b1.animate.move_to(l_ram_val),
            run_time=0.75,
        )
        self.play(FadeOut(pkt_b1), Transform(l_ram_val, T("x = 1", 24, PURPLE, MONO, BOLD).move_to(l_ram_val)), run_time=0.35)

        # Step 5: Thread A resumes & overwrites x = 1!
        self.play(FadeOut(preempt_bg, preempt_txt), la_box.animate.set_stroke(RED, opacity=1.0), run_time=0.4)
        pkt_a1 = T("1", 20, RED, MONO, BOLD).move_to(la_reg)
        self.play(
            Transform(la_act, T("3. STORE 1 (OVERWRITE!)", 12, RED, MONO, BOLD).move_to(la_act)),
            pkt_a1.animate.move_to(l_ram_val),
            run_time=0.85,
        )
        self.play(
            FadeOut(pkt_a1),
            l_ram_box.animate.set_stroke(RED).set_fill(RED, opacity=0.2),
            Transform(l_ram_val, T("x = 1 (expected 2!)", 16, RED, MONO, BOLD).move_to(l_ram_val)),
            run_time=0.5,
        )

        l_banner = RoundedRectangle(width=5.8, height=0.78, corner_radius=0.12, color=RED, fill_color=RED, fill_opacity=0.16, stroke_width=2).move_to([lx, -2.85, 0])
        l_btxt = T("LOST UPDATE: A overwrote B's work", 17, RED, weight=BOLD).move_to(l_banner)
        self.play(FadeIn(l_banner, l_btxt), run_time=0.6)
        self.wait(0.8)

        # ---- RIGHT HALF: MUTEX LOCK ----
        rx = 3.45
        r_hdr = T("Protected by Mutex (threading.Lock)", 21, GREEN, weight=BOLD).move_to([rx, 2.75, 0])

        r_ram_box = RoundedRectangle(width=2.6, height=0.95, corner_radius=0.14, color=GREY, fill_color=GREY, fill_opacity=0.12, stroke_width=2).move_to([rx - 1.35, 1.75, 0])
        r_ram_lbl = T("SHARED RAM", 12, SUB, MONO).move_to([rx - 1.35, 2.02, 0])
        r_ram_val = T("x = 0", 24, TXT, MONO, BOLD).move_to([rx - 1.35, 1.58, 0])

        gate_box = RoundedRectangle(width=2.7, height=0.95, corner_radius=0.14, color=GREEN, fill_color=GREEN, fill_opacity=0.16, stroke_width=2).move_to([rx + 1.55, 1.75, 0])
        gate_lbl = T("MUTEX GATE", 12, GREEN, MONO, BOLD).move_to([rx + 1.55, 2.02, 0])
        gate_st = T("UNLOCKED", 18, GREEN, MONO, BOLD).move_to([rx + 1.55, 1.58, 0])

        ra_x, rb_x = rx - 1.65, rx + 1.65
        ra_box = RoundedRectangle(width=2.7, height=2.25, corner_radius=0.14, color=BLUE, fill_color=BLUE, fill_opacity=0.12, stroke_width=2).move_to([ra_x, -0.35, 0])
        ra_hdr = T("Thread A", 17, BLUE, weight=BOLD).move_to([ra_x, 0.50, 0])
        ra_reg = T("reg_A = ?", 17, SUB, MONO).move_to([ra_x, -0.10, 0])
        ra_act = T("idle", 14, SUB, MONO).move_to([ra_x, -0.95, 0])

        rb_box = RoundedRectangle(width=2.7, height=2.25, corner_radius=0.14, color=PURPLE, fill_color=PURPLE, fill_opacity=0.12, stroke_width=2).move_to([rb_x, -0.35, 0])
        rb_hdr = T("Thread B", 17, PURPLE, weight=BOLD).move_to([rb_x, 0.50, 0])
        rb_reg = T("reg_B = ?", 17, SUB, MONO).move_to([rb_x, -0.10, 0])
        rb_act = T("idle", 14, SUB, MONO).move_to([rb_x, -0.95, 0])

        self.play(
            FadeIn(r_hdr),
            FadeIn(r_ram_box, r_ram_lbl, r_ram_val),
            FadeIn(gate_box, gate_lbl, gate_st),
            FadeIn(ra_box, ra_hdr, ra_reg, ra_act),
            FadeIn(rb_box, rb_hdr, rb_reg, rb_act),
            run_time=0.8,
        )

        # Thread A acquires Lock
        self.play(
            gate_box.animate.set_stroke(BLUE).set_fill(BLUE, opacity=0.22),
            Transform(gate_st, T("HELD BY A", 17, BLUE, MONO, BOLD).move_to(gate_st)),
            Transform(ra_act, T("with lock: LOAD 0", 13, BLUE, MONO, BOLD).move_to(ra_act)),
            run_time=0.65,
        )

        # Thread B arrives and is BLOCKED!
        blk_bg = RoundedRectangle(width=2.45, height=0.42, corner_radius=0.08, color=AMBER, fill_color=AMBER, fill_opacity=0.20, stroke_width=1.8).move_to([rb_x, -1.78, 0])
        blk_txt = T("BLOCKED (waiting)", 13, AMBER, MONO, BOLD).move_to(blk_bg)
        self.play(
            Transform(rb_act, T("acquire(lock)...", 13, AMBER, MONO, BOLD).move_to(rb_act)),
            rb_box.animate.set_stroke(AMBER),
            FadeIn(blk_bg, blk_txt),
            run_time=0.65,
        )

        # Thread A finishes atomically: LOAD 0 -> ADD 1 -> STORE 1
        self.play(Transform(ra_reg, T("reg_A = 0 -> 1", 16, BLUE, MONO, BOLD).move_to(ra_reg)), run_time=0.55)
        pkt_ra1 = T("1", 20, BLUE, MONO, BOLD).move_to(ra_reg)
        self.play(
            Transform(ra_act, T("STORE x = 1; release", 12.5, GREEN, MONO, BOLD).move_to(ra_act)),
            pkt_ra1.animate.move_to(r_ram_val),
            run_time=0.75,
        )
        self.play(
            FadeOut(pkt_ra1),
            Transform(r_ram_val, T("x = 1", 24, BLUE, MONO, BOLD).move_to(r_ram_val)),
            gate_box.animate.set_stroke(PURPLE).set_fill(PURPLE, opacity=0.22),
            Transform(gate_st, T("HELD BY B", 17, PURPLE, MONO, BOLD).move_to(gate_st)),
            FadeOut(blk_bg, blk_txt),
            rb_box.animate.set_stroke(PURPLE),
            run_time=0.7,
        )

        # Thread B now enters, reads FRESH 1 -> ADD 1 -> STORE 2
        pkt_rb1 = T("1", 20, PURPLE, MONO, BOLD).move_to(r_ram_val)
        self.play(
            Transform(rb_act, T("LOAD fresh x = 1", 13, PURPLE, MONO, BOLD).move_to(rb_act)),
            pkt_rb1.animate.move_to(rb_reg),
            run_time=0.75,
        )
        self.play(FadeOut(pkt_rb1), Transform(rb_reg, T("reg_B = 1 -> 2", 16, PURPLE, MONO, BOLD).move_to(rb_reg)), run_time=0.55)

        pkt_rb2 = T("2", 20, GREEN, MONO, BOLD).move_to(rb_reg)
        self.play(
            Transform(rb_act, T("STORE x = 2; release", 12.5, GREEN, MONO, BOLD).move_to(rb_act)),
            pkt_rb2.animate.move_to(r_ram_val),
            run_time=0.75,
        )
        self.play(
            FadeOut(pkt_rb2),
            r_ram_box.animate.set_stroke(GREEN).set_fill(GREEN, opacity=0.20),
            Transform(r_ram_val, T("x = 2  (exact!)", 20, GREEN, MONO, BOLD).move_to(r_ram_val)),
            gate_box.animate.set_stroke(GREEN).set_fill(GREEN, opacity=0.16),
            Transform(gate_st, T("UNLOCKED", 18, GREEN, MONO, BOLD).move_to(gate_st)),
            run_time=0.6,
        )

        r_banner = RoundedRectangle(width=5.8, height=0.78, corner_radius=0.12, color=GREEN, fill_color=GREEN, fill_opacity=0.16, stroke_width=2).move_to([rx, -2.85, 0])
        r_btxt = T("INVARIANT PRESERVED: x = 2 (0 lost)", 17, GREEN, weight=BOLD).move_to(r_banner)
        self.play(FadeIn(r_banner, r_btxt), run_time=0.6)
        self.wait(2.2)
