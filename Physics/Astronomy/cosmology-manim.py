# Animation stack: Manim (the vault's standard).
# Render:  manim -qk cosmology-manim.py FriedmannFates
# then copy the MP4 beside the card and delete media/ and __pycache__/.
"""Cosmology — Four Friedmann expansion curves unfurling from Today into past & future.

Act 1  Today (t = t0, a = 1) with the shared present expansion slope H0
Act 2  Rewind into the past: Closed, Flat Matter (9.7 Gyr Age Crisis!), Open, and Flat LCDM (13.8 Gyr)
Act 3  Unfurl into the future: Big Crunch vs Coasting vs Accelerating Dark Energy
"""

import math
import numpy as np
from manim import *

BG = "#1e1e1e"
GREY = ManimColor("#888888")
BLUE = ManimColor("#2563eb")
GREEN = ManimColor("#059669")
TEAL = ManimColor("#0891b2")
AMBER = ManimColor("#f59e0b")
RED = ManimColor("#dc2626")
TXT = ManimColor("#e2e8f0")
SUB = ManimColor("#94a3b8")
FONT, MONO = "Helvetica Neue", "Menlo"

H0_SI = 67.4 * 1000.0 / 3.085677581e22
GYR_S = 365.25 * 86400.0 * 1e9
INV_H0_GYR = 1.0 / (H0_SI * GYR_S)  # 14.51 Gyr


def T(s: str, size: int = 18, color=TXT, font: str = FONT, weight=NORMAL):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def integrate_branch(om: float, ol: float, forward: bool, a_max: float = 2.32, t_limit: float = 20.0):
    """Integrate Friedmann equation from Today (t=0, a=1) either backward (past) or forward (future)."""
    ok = 1.0 - om - ol
    dtau = 0.004
    pts_t, pts_a = [0.0], [1.0]
    a, tau = 1.0, 0.0
    if not forward:
        for _ in range(1800):
            rad = om / a + ok + ol * (a**2)
            if rad <= 0.0 or a <= 0.005:
                break
            k1 = math.sqrt(rad)
            a_mid = max(a - 0.5 * dtau * k1, 0.001)
            rad2 = om / a_mid + ok + ol * (a_mid**2)
            if rad2 <= 0.0:
                break
            a = a - dtau * math.sqrt(rad2)
            tau -= dtau
            if a <= 0.005:
                pts_t.append(tau * INV_H0_GYR)
                pts_a.append(0.0)
                break
            pts_t.append(tau * INV_H0_GYR)
            pts_a.append(a)
    else:
        sign = 1.0
        for _ in range(2500):
            rad = om / a + ok + ol * (a**2)
            if rad <= 1e-5 and sign > 0:
                sign = -1.0
                a -= 0.002
                rad = max(om / a + ok + ol * (a**2), 1e-6)
            k1 = sign * math.sqrt(max(rad, 0.0))
            a_mid = max(a + 0.5 * dtau * k1, 0.001)
            rad2 = om / a_mid + ok + ol * (a_mid**2)
            if rad2 <= 0.0 and sign > 0:
                sign = -1.0
                continue
            k2 = sign * math.sqrt(max(rad2, 0.0))
            a = a + dtau * k2
            tau += dtau
            t_gyr = tau * INV_H0_GYR
            if a <= 0.005 and sign < 0:
                pts_t.append(t_gyr)
                pts_a.append(0.0)
                break
            if a > a_max or t_gyr > t_limit:
                pts_t.append(min(t_gyr, t_limit))
                pts_a.append(min(a, a_max))
                break
            pts_t.append(t_gyr)
            pts_a.append(a)
    return pts_t, pts_a


def make_curve(axes: Axes, ts, ys, color, stroke_width=3.2, dashed=False):
    pts = [axes.c2p(t, y) for t, y in zip(ts[::3], ys[::3])]
    if pts[-1] is not axes.c2p(ts[-1], ys[-1]):
        pts.append(axes.c2p(ts[-1], ys[-1]))
    path = VMobject(color=color, stroke_width=stroke_width)
    path.set_points_as_corners(pts)
    if dashed:
        return DashedVMobject(path, num_dashes=max(12, int(len(pts) / 4)), dashed_ratio=0.58)
    return path


class FriedmannFates(Scene):
    def construct(self):
        self.camera.background_color = BG

        title = T("Four Friedmann Universes — Same Expansion Today, Opposite Fates", 25, TXT, weight=BOLD).to_edge(UP, buff=0.26)
        self.play(FadeIn(title), run_time=0.6)

        axes = Axes(
            x_range=[-16, 21, 5],
            y_range=[0, 2.5, 0.5],
            x_length=11.4,
            y_length=5.35,
            axis_config={"color": GREY, "stroke_width": 1.8, "include_tip": True, "tip_length": 0.16},
            x_axis_config={"numbers_to_include": [-15, -10, -5, 0, 5, 10, 15, 20], "font_size": 16},
            y_axis_config={"numbers_to_include": [0.5, 1.0, 1.5, 2.0], "font_size": 16},
        ).shift(DOWN * 0.35 + RIGHT * 0.25)

        x_lbl = T("Time Relative to Today, t − t₀ (Gyr)", 16, SUB).next_to(axes.x_axis, DOWN, buff=0.35)
        y_lbl = T("Scale Factor a(t)", 16, SUB).rotate(PI / 2).next_to(axes.y_axis, LEFT, buff=0.52)

        today_line = DashedLine(axes.c2p(0, 0), axes.c2p(0, 2.42), color=GREY, stroke_opacity=0.45, stroke_width=1.6)
        today_dot = Dot(axes.c2p(0, 1.0), color=BLUE, radius=0.09).set_z_index(10)
        today_lbl = T("Today (a = 1)", 15, BLUE, MONO, BOLD).next_to(today_dot, DR, buff=0.16).shift(DOWN * 0.05)

        # Shared Hubble tangent slope at Today: a(t) = 1 + t / 14.51
        slope_line = Line(
            axes.c2p(-3.5, 1.0 - 3.5 / INV_H0_GYR),
            axes.c2p(3.5, 1.0 + 3.5 / INV_H0_GYR),
            color=BLUE, stroke_width=2.2, stroke_opacity=0.65,
        )
        slope_lbl = T("shared slope H₀", 14, BLUE, MONO).move_to(axes.c2p(5.2, 1.38))

        self.play(Create(axes), FadeIn(x_lbl, y_lbl), run_time=0.9)
        self.play(Create(today_line), FadeIn(today_dot, today_lbl), Create(slope_line), FadeIn(slope_lbl), run_time=0.8)
        self.wait(0.5)

        # Legend box top-left (stays clear of all curves!)
        leg_items = [
            ("Flat ΛCDM  (Ours: Ωm=0.315, ΩΛ=0.685)", GREEN),
            ("Open Matter  (Ωm=0.3, ΩΛ=0)", TEAL),
            ("Flat Matter / EdS  (Ωm=1.0, ΩΛ=0)", AMBER),
            ("Closed Big Crunch  (Ωm=4.0, ΩΛ=0)", RED),
        ]
        leg_rows = VGroup()
        for txt_s, col in leg_items:
            sw = Line(ORIGIN, RIGHT * 0.42, color=col, stroke_width=3.6)
            lb = T(txt_s, 13.5, col, MONO, BOLD if col == GREEN else NORMAL)
            leg_rows.add(VGroup(sw, lb).arrange(RIGHT, buff=0.16))
        leg_rows.arrange(DOWN, aligned_edge=LEFT, buff=0.13)
        leg_bg = RoundedRectangle(
            width=leg_rows.width + 0.36, height=leg_rows.height + 0.28,
            corner_radius=0.10, color=GREY, stroke_opacity=0.4, fill_color=BG, fill_opacity=0.85, stroke_width=1.4
        )
        legend = VGroup(leg_bg, leg_rows.move_to(leg_bg)).move_to(axes.c2p(-9.6, 2.04))
        self.play(FadeIn(legend), run_time=0.6)

        # Build past & future curves for all 4 models
        specs = [
            (0.315, 0.685, GREEN, 4.2, False),
            (0.30, 0.0, TEAL, 2.8, True),
            (1.0, 0.0, AMBER, 3.0, False),
            (4.0, 0.0, RED, 2.8, True),
        ]
        past_curves = []
        future_curves = []
        past_ages = []
        for om, ol, col, sw, dsh in specs:
            tp, ap = integrate_branch(om, ol, forward=False)
            tf, af = integrate_branch(om, ol, forward=True)
            past_curves.append(make_curve(axes, tp, ap, col, sw, dsh))
            future_curves.append(make_curve(axes, tf, af, col, sw, dsh))
            past_ages.append(tp[-1])

        # ---- ACT 2: REWIND INTO THE PAST FROM TODAY ----
        act2_badge = T("Step 1: Rewind from Today to the Big Bang (a = 0)", 17, AMBER, weight=BOLD).move_to(axes.c2p(10.0, 2.60))
        self.play(FadeIn(act2_badge), FadeOut(slope_line, slope_lbl), run_time=0.5)

        # Draw Closed, Flat Matter, Open first to reveal the Age Crisis!
        self.play(
            Create(past_curves[3]),
            Create(past_curves[2]),
            Create(past_curves[1]),
            run_time=2.2,
            rate_func=smooth,
        )

        # Mark Oldest Stars (~13 Gyr) vs Flat Matter (9.7 Gyr) -> AGE CRISIS!
        stars_line = DashedLine(axes.c2p(-13.0, 0), axes.c2p(-13.0, 1.32), color=RED, stroke_width=2.0)
        stars_lbl = T("Oldest stars\n(~13 Gyr)", 13, RED, MONO, BOLD).next_to(axes.c2p(-13.0, 1.32), UP, buff=0.08)
        eds_dot = Dot(axes.c2p(past_ages[2], 0), color=AMBER, radius=0.08)
        eds_line = DashedLine(axes.c2p(past_ages[2], 0.05), axes.c2p(past_ages[2], 0.90), color=AMBER, stroke_width=1.8, stroke_opacity=0.75)
        eds_lbl = T("9.7 Gyr\n(too young!)", 12.5, AMBER, MONO, BOLD).next_to(axes.c2p(past_ages[2], 0.90), UP, buff=0.08)
        self.play(Create(stars_line), Create(eds_line), FadeIn(stars_lbl, eds_dot, eds_lbl), run_time=0.85)
        self.wait(0.8)

        # Now rewind OUR Flat LCDM curve past 13 Gyr -> 13.8 Gyr!
        lcdm_dot = Dot(axes.c2p(past_ages[0], 0), color=GREEN, radius=0.09)
        lcdm_lbl = T("13.8 Gyr ✓", 14, GREEN, MONO, BOLD).next_to(lcdm_dot, UL, buff=0.10).shift(UP * 0.25 + RIGHT * 0.15)
        self.play(Create(past_curves[0]), run_time=1.8, rate_func=smooth)
        self.play(FadeIn(lcdm_dot, lcdm_lbl), run_time=0.6)
        self.wait(0.9)

        # ---- ACT 3: UNFURL INTO THE FUTURE ----
        act3_badge = T("Step 2: Unfurl into the Future (t > t₀)", 17, GREEN, weight=BOLD).move_to(act2_badge)
        self.play(
            Transform(act2_badge, act3_badge),
            FadeOut(eds_lbl, eds_line, stars_line, stars_lbl),
            run_time=0.6,
        )

        self.play(
            Create(future_curves[3]),
            Create(future_curves[2]),
            Create(future_curves[1]),
            Create(future_curves[0]),
            run_time=2.8,
            rate_func=smooth,
        )

        crunch_lbl = T("Big Crunch", 14, RED, MONO, BOLD).move_to(axes.c2p(17.4, 0.85))
        coast_lbl = T("Decelerating", 13.5, AMBER, MONO).move_to(axes.c2p(17.5, 1.72))
        accel_lbl = T("Accelerating (Λ)!", 15, GREEN, MONO, BOLD).move_to(axes.c2p(6.8, 2.02))
        self.play(FadeIn(crunch_lbl, coast_lbl, accel_lbl), run_time=0.7)
        self.wait(2.4)
