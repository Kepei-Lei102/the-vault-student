# Animation stack: Manim (the vault's standard).
# Render:  manim -qk gf-sicherman-manim.py SichermanFactorisation
# then copy the MP4 beside the card and delete media/ and __pycache__/.
"""Generating Functions — factoring standard dice into Sicherman dice.

Ch 1  Standard dice D(x) = x + x^2 + ... + x^6 and the triangular sum distribution (2..12)
Ch 2  Factor D(x)^2 into four irreducible tiles per die over Z[x]
Ch 3  Slide one (1 - x + x^2) tile from Die 1 to Die 2 — product & sum bars stay 100% locked!
Ch 4  Expand the regrouped tiles -> Sicherman Dice {1,2,2,3,3,4} & {1,3,4,5,6,8}
"""

from manim import *

BG = "#1e1e1e"
GREY = ManimColor("#888888")
BLUE = ManimColor("#2563eb")
PURPLE = ManimColor("#7c3aed")
GREEN = ManimColor("#059669")
AMBER = ManimColor("#f59e0b")
TEAL = ManimColor("#0891b2")
TXT = ManimColor("#e2e8f0")
SUB = ManimColor("#94a3b8")
FONT, MONO = "Helvetica Neue", "Menlo"


def T(s: str, size: int = 20, color=TXT, font: str = FONT, weight=NORMAL):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def make_tile(label: str, color, width: float = 1.85, height: float = 0.64):
    rect = RoundedRectangle(width=width, height=height, corner_radius=0.11, color=color, fill_color=color, fill_opacity=0.18, stroke_width=2.2)
    txt = T(label, 18, TXT, MONO, BOLD).move_to(rect)
    return VGroup(rect, txt)


class SichermanFactorisation(Scene):
    def construct(self):
        self.camera.background_color = BG

        title = T("Generating Functions: Factoring Two Standard Dice into Sicherman Dice", 24, TXT, weight=BOLD).to_edge(UP, buff=0.25)
        self.play(FadeIn(title), run_time=0.6)

        # ---- BOTTOM: SUM DISTRIBUTION BAR CHART (2..12) ----
        sums = list(range(2, 13))
        counts = [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
        base_y = -3.15
        bar_w = 0.62
        gap = 0.86
        x0 = -5 * gap

        chart_lbl = T("Two-Die Sum Distribution  [x^n] P(x)·Q(x)", 16, SUB).move_to([-1.95, -1.05, 0])
        baseline = Line([x0 - 0.6, base_y, 0], [-x0 + 0.6, base_y, 0], color=GREY, stroke_width=1.8)
        bars = VGroup()
        sum_lbls = VGroup()
        cnt_lbls = VGroup()
        for i, (s, c) in enumerate(zip(sums, counts)):
            cx = x0 + i * gap
            h = c * 0.25
            b = Rectangle(width=bar_w, height=h, color=BLUE, fill_color=BLUE, fill_opacity=0.28, stroke_width=2)
            b.move_to([cx, base_y + h / 2, 0])
            sl = T(str(s), 15, SUB, MONO).move_to([cx, base_y - 0.28, 0])
            cl = T(str(c), 14, TXT, MONO, BOLD).move_to([cx, base_y + h + 0.20, 0])
            bars.add(b)
            sum_lbls.add(sl)
            cnt_lbls.add(cl)

        # ---- ACT 1: STANDARD DICE POLYNOMIALS ----
        d1_lbl = T("Die 1:", 19, BLUE, weight=BOLD).move_to([-5.65, 2.15, 0])
        d2_lbl = T("Die 2:", 19, PURPLE, weight=BOLD).move_to([-5.65, 1.15, 0])

        std1 = T("x + x² + x³ + x⁴ + x⁵ + x⁶   ->   {1, 2, 3, 4, 5, 6}", 20, TXT, MONO).next_to(d1_lbl, RIGHT, buff=0.35)
        std2 = T("x + x² + x³ + x⁴ + x⁵ + x⁶   ->   {1, 2, 3, 4, 5, 6}", 20, TXT, MONO).next_to(d2_lbl, RIGHT, buff=0.35)

        self.play(
            FadeIn(d1_lbl, std1, d2_lbl, std2),
            FadeIn(chart_lbl, baseline),
            LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.04),
            FadeIn(sum_lbls, cnt_lbls),
            run_time=1.4,
        )
        self.wait(0.9)

        # ---- ACT 2: FACTOR OVER Z[x] INTO 4 TILES EACH ----
        note1 = T("Factor D(x) completely over Z[x]  (check at x = 1:  1 × 2 × 3 × 1 = 6 faces)", 16, AMBER).move_to([0, 2.95, 0])

        def row_tiles(y):
            t0 = make_tile("x", TEAL, width=0.95)
            t1 = make_tile("1 + x", BLUE, width=1.45)
            t2 = make_tile("1 + x + x²", PURPLE, width=2.05)
            t3 = make_tile("1 - x + x²", AMBER, width=2.05)
            grp = VGroup(t0, t1, t2, t3).arrange(RIGHT, buff=0.22)
            grp.move_to([-1.25, y, 0])
            return grp

        r1_tiles = row_tiles(2.05)
        r2_tiles = row_tiles(1.05)

        at1_tags = VGroup(
            T("= 1", 13, TEAL, MONO).next_to(r1_tiles[0], UP, buff=0.08),
            T("= 2", 13, BLUE, MONO).next_to(r1_tiles[1], UP, buff=0.08),
            T("= 3", 13, PURPLE, MONO).next_to(r1_tiles[2], UP, buff=0.08),
            T("= 1 (free!)", 13, AMBER, MONO, BOLD).next_to(r1_tiles[3], UP, buff=0.08),
        )

        self.play(
            FadeOut(std1, std2),
            FadeIn(note1),
            FadeIn(r1_tiles, r2_tiles),
            run_time=0.9,
        )
        self.play(FadeIn(at1_tags), run_time=0.6)
        self.wait(0.8)

        # ---- ACT 3: SLIDE THE AMBER (1 - x + x^2) TILE FROM DIE 1 TO DIE 2! ----
        movable = r1_tiles[3]
        target_pos = r2_tiles[3].get_center() + RIGHT * 2.27
        note2 = T("Move (1 - x + x²) from Die 1 to Die 2: product D(x)² is UNCHANGED!", 17, GREEN, weight=BOLD).move_to([0, 0.15, 0])

        self.play(
            FadeOut(at1_tags),
            movable[0].animate.set_fill(AMBER, opacity=0.38).set_stroke(AMBER, width=3.5),
            run_time=0.45,
        )
        self.play(
            movable.animate.move_to(target_pos),
            FadeIn(note2),
            run_time=1.35,
            rate_func=smooth,
        )

        # Pulse bottom bar chart emerald to show sum distribution is 100% invariant!
        lock_badge = RoundedRectangle(width=3.65, height=0.46, corner_radius=0.10, color=GREEN, fill_color=GREEN, fill_opacity=0.20, stroke_width=2).move_to([3.35, -1.05, 0])
        lock_txt = T("SUMS 100% UNCHANGED!", 15, GREEN, MONO, BOLD).move_to(lock_badge)
        self.play(
            bars.animate.set_color(GREEN).set_fill(GREEN, opacity=0.32),
            FadeIn(lock_badge, lock_txt),
            run_time=0.85,
        )
        self.wait(0.9)

        # ---- ACT 4: EXPAND THE NEW POLYNOMIALS -> SICHERMAN DICE ----
        exp1_arr = T("=", 20, GREEN, MONO, BOLD).next_to(r1_tiles[2], RIGHT, buff=0.25)
        exp1_poly = T("x + 2x² + 2x³ + x⁴", 18, TXT, MONO).next_to(exp1_arr, RIGHT, buff=0.22)
        exp1_faces = T("{1, 2, 2, 3, 3, 4}", 19, GREEN, MONO, BOLD).next_to(exp1_poly, RIGHT, buff=0.32)

        # Shift Row 2 slightly left to make room for expansion on right, OR expand cleanly below!
        r2_group = VGroup(r2_tiles, movable)
        self.play(
            FadeOut(note1),
            FadeIn(exp1_arr, exp1_poly, exp1_faces),
            run_time=0.9,
        )
        self.wait(0.5)

        # Transform Row 2 tiles cleanly into their expanded Sicherman polynomial + faces (column-aligned!)
        exp2_full = T("x + x³ + x⁴ + x⁵ + x⁶ + x⁸   ->   {1, 3, 4, 5, 6, 8}", 19, GREEN, MONO, BOLD).next_to(d2_lbl, RIGHT, buff=0.35)
        self.play(
            ReplacementTransform(r2_group, exp2_full),
            run_time=1.0,
        )

        # Also clean up Row 1 into matching column-aligned final display
        exp1_full = T("x + 2x² + 2x³ + x⁴           ->   {1, 2, 2, 3, 3, 4}", 19, GREEN, MONO, BOLD).next_to(d1_lbl, RIGHT, buff=0.35)
        self.play(
            ReplacementTransform(VGroup(r1_tiles[0], r1_tiles[1], r1_tiles[2], exp1_arr, exp1_poly, exp1_faces), exp1_full),
            Transform(note2, T("Sicherman Dice (1978) — unique non-standard 6-sided twin pair!", 18, AMBER, weight=BOLD).move_to([0, 0.15, 0])),
            run_time=0.95,
        )
        self.wait(2.4)
