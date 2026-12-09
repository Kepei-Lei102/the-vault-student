# Animation stack: Manim (the vault's standard).
# Render:  manim -qk curved-mirrors-manim.py ConcaveMirrorSweep
# then copy the MP4 beside the card and delete media/ and __pycache__/.
"""Curved Mirrors — Sweeping an object across a concave mirror's 5 regimes.

Demonstrates how one law of reflection produces:
  1. u > 2f       -> real, inverted, diminished
  2. u = 2f       -> real, inverted, same size (1:1)
  3. f < u < 2f   -> real, inverted, enlarged
  4. u = f        -> parallel reflected rays (headlight / collimator)
  5. 0 < u < f    -> virtual, upright, enlarged behind mirror (dentist's mirror)
"""

import numpy as np
from manim import *

BG = "#1e1e1e"
GREY = ManimColor("#888888")
BLUE = ManimColor("#2563eb")
GREEN = ManimColor("#059669")
CYAN = ManimColor("#0891b2")
AMBER = ManimColor("#f59e0b")
RED = ManimColor("#dc2626")
PURPLE = ManimColor("#7c3aed")
TXT = ManimColor("#e2e8f0")
SUB = ManimColor("#94a3b8")
FONT, MONO = "Helvetica Neue", "Menlo"


def T(s: str, size: int = 18, color=TXT, font: str = FONT, weight=NORMAL):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


class ConcaveMirrorSweep(Scene):
    def construct(self):
        self.camera.background_color = BG

        # Layout coordinates
        Y0 = -0.35          # optical axis y
        XV = 1.65           # mirror vertex x
        F_LEN = 1.60        # focal length in scene units
        HO = 0.92           # object height
        MIRROR_H = 2.25

        title = T("Concave Mirror — One Reflection Law, Five Regimes", 26, TXT, weight=BOLD).to_edge(UP, buff=0.25)
        self.play(FadeIn(title), run_time=0.5)

        # Principal axis
        axis = DashedLine([-6.3, Y0, 0], [6.3, Y0, 0], color=GREY, stroke_width=1.4, stroke_opacity=0.65)

        # Concave mirror arc + back hatching
        ys = np.linspace(-MIRROR_H, MIRROR_H, 100)
        pts = [np.array([XV - 0.065 * (y ** 2), Y0 + y, 0.0]) for y in ys]
        mirror_arc = VMobject(color=CYAN, stroke_width=4.5).set_points_as_corners(pts)
        hatches = VGroup()
        for yh in np.linspace(-MIRROR_H + 0.14, MIRROR_H - 0.14, 15):
            xh = XV - 0.065 * (yh ** 2)
            hatches.add(Line([xh + 0.04, Y0 + yh, 0], [xh + 0.24, Y0 + yh - 0.14, 0], color=GREY, stroke_width=1.2, stroke_opacity=0.6))

        # C, F, V markers
        markers = VGroup()
        for xp, lbl, col, dir_vec in [
            (XV - 2 * F_LEN, "C (2f)", SUB, DOWN),
            (XV - F_LEN, "F", AMBER, DOWN),
            (XV, "V", CYAN, DR),
        ]:
            d = Dot([xp, Y0, 0], color=col, radius=0.065)
            lb = T(lbl, 14, col, MONO, BOLD).next_to(d, dir_vec, buff=0.14)
            markers.add(d, lb)

        # Side annotations
        front_lbl = T("IN FRONT (Real side: v > 0)", 13, SUB, MONO).move_to([-2.4, Y0 - 2.62, 0])
        back_lbl = T("BEHIND (Virtual side: v < 0)", 13, SUB, MONO).move_to([4.15, Y0 - 2.62, 0])

        self.play(Create(axis), Create(mirror_arc), FadeIn(hatches, markers, front_lbl, back_lbl), run_time=0.8)

        # Dynamic state: u in units of F_LEN (initially 3.0f)
        u_trk = ValueTracker(3.0)
        mode_flag = {"parallel": False}

        def build_diagram():
            u_fac = u_trk.get_value()
            u = u_fac * F_LEN
            xo = XV - u
            grp = VGroup()

            # Object arrow (blue)
            obj = Arrow([xo, Y0, 0], [xo, Y0 + HO, 0], buff=0, color=BLUE, stroke_width=5, max_tip_length_to_length_ratio=0.22)
            obj_lbl = T("Object", 13.5, BLUE, MONO, BOLD).next_to(obj, UP, buff=0.08)
            grp.add(obj, obj_lbl)

            if mode_flag["parallel"] or abs(u_fac - 1.0) < 0.03:
                # u = f: parallel reflected rays!
                # Ray 1: parallel -> hits (XV, Y0+HO) -> reflects through F (XV-F_LEN, Y0)
                grp.add(Line([xo, Y0 + HO, 0], [XV, Y0 + HO, 0], color=RED, stroke_width=2.4))
                slope = HO / F_LEN
                y_bot_limit = Y0 - 2.15
                x_end1 = max(-5.6, XV + (y_bot_limit - (Y0 + HO)) / slope)
                grp.add(Line([XV, Y0 + HO, 0], [x_end1, Y0 + HO + slope * (x_end1 - XV), 0], color=RED, stroke_width=2.4))
                # Ray 2: to vertex V -> equal angles -> EXACT same slope!
                grp.add(Line([xo, Y0 + HO, 0], [XV, Y0, 0], color=PURPLE, stroke_width=2.4))
                x_end2 = max(-5.6, XV + (y_bot_limit - Y0) / slope)
                grp.add(Line([XV, Y0, 0], [x_end2, Y0 + slope * (x_end2 - XV), 0], color=PURPLE, stroke_width=2.4))
                # Dashed backward extensions (stop cleanly below HUD box!)
                y_top_limit = 1.92
                x_r1 = min(4.8, XV + (y_top_limit - (Y0 + HO)) / slope)
                x_r2 = min(4.8, XV + (y_top_limit - Y0) / slope)
                grp.add(DashedLine([XV, Y0 + HO, 0], [x_r1, Y0 + HO + slope * (x_r1 - XV), 0], color=RED, stroke_width=1.6, stroke_opacity=0.55))
                grp.add(DashedLine([XV, Y0, 0], [x_r2, Y0 + slope * (x_r2 - XV), 0], color=PURPLE, stroke_width=1.6, stroke_opacity=0.55))
                return grp

            # Compute exact image position & height from 1/v = 1/f - 1/u
            v = (F_LEN * u) / (u - F_LEN)
            m = -v / u
            hi = m * HO
            xi = XV - v  # if v > 0 (real), xi < XV; if v < 0 (virtual), xi > XV!

            if v > 0:
                # REAL IMAGE (solid green arrow in front of mirror)
                img = Arrow([xi, Y0, 0], [xi, Y0 + hi, 0], buff=0, color=GREEN, stroke_width=5, max_tip_length_to_length_ratio=0.22)
                img_lbl = T("Real Image", 13.5, GREEN, MONO, BOLD).next_to(img, DOWN, buff=0.08)
                grp.add(img, img_lbl)

                # Ray 1 (RED): parallel to mirror, then reflects through F to image tip (and slightly past)
                grp.add(Line([xo, Y0 + HO, 0], [XV, Y0 + HO, 0], color=RED, stroke_width=2.3))
                grp.add(Line([XV, Y0 + HO, 0], [xi, Y0 + hi, 0], color=RED, stroke_width=2.3))

                # Ray 2 (PURPLE): to vertex V, reflects symmetrically to image tip
                grp.add(Line([xo, Y0 + HO, 0], [XV, Y0, 0], color=PURPLE, stroke_width=2.3))
                grp.add(Line([XV, Y0, 0], [xi, Y0 + hi, 0], color=PURPLE, stroke_width=2.3))

                # Ray 3 (AMBER): through F to mirror (hits at y = Y0 + hi), reflects parallel to image tip
                if abs(hi) <= MIRROR_H * 1.02:
                    grp.add(Line([xo, Y0 + HO, 0], [XV, Y0 + hi, 0], color=AMBER, stroke_width=2.3))
                    grp.add(Line([XV, Y0 + hi, 0], [xi, Y0 + hi, 0], color=AMBER, stroke_width=2.3))
            else:
                # VIRTUAL IMAGE (dashed green arrow behind mirror, xi > XV, hi > 0)
                img_stem = DashedLine([xi, Y0, 0], [xi, Y0 + hi, 0], color=GREEN, stroke_width=4.2)
                tip = Triangle(color=GREEN, fill_color=GREEN, fill_opacity=1.0).scale(0.11).move_to([xi, Y0 + hi, 0])
                img_lbl = T("Virtual Image\n(upright,\nlarger)", 13.5, GREEN, MONO, BOLD).next_to(img_stem, RIGHT, buff=0.22)
                grp.add(img_stem, tip, img_lbl)

                # Ray 1 (RED): parallel -> reflects through F; backward dashed to virtual tip
                grp.add(Line([xo, Y0 + HO, 0], [XV, Y0 + HO, 0], color=RED, stroke_width=2.3))
                slope1 = HO / F_LEN
                x_left1 = max(-3.6, XV + (Y0 - 2.15 - (Y0 + HO)) / slope1)
                grp.add(Line([XV, Y0 + HO, 0], [x_left1, Y0 + HO + slope1 * (x_left1 - XV), 0], color=RED, stroke_width=2.3))
                grp.add(DashedLine([XV, Y0 + HO, 0], [xi, Y0 + hi, 0], color=RED, stroke_width=1.7, stroke_opacity=0.8))

                # Ray 2 (PURPLE): to vertex V -> reflects down-left; backward dashed to virtual tip
                grp.add(Line([xo, Y0 + HO, 0], [XV, Y0, 0], color=PURPLE, stroke_width=2.3))
                slope2 = HO / u
                x_left2 = max(-2.5, XV + (Y0 - 2.15 - Y0) / slope2)
                grp.add(Line([XV, Y0, 0], [x_left2, Y0 + slope2 * (x_left2 - XV), 0], color=PURPLE, stroke_width=2.3))
                grp.add(DashedLine([XV, Y0, 0], [xi, Y0 + hi, 0], color=PURPLE, stroke_width=1.7, stroke_opacity=0.8))

                # Ray 3 (AMBER): aimed away from F to mirror at height hi -> reflects parallel; dashed back
                if abs(hi) <= MIRROR_H * 1.05:
                    grp.add(Line([xo, Y0 + HO, 0], [XV, Y0 + hi, 0], color=AMBER, stroke_width=2.3))
                    grp.add(Line([XV, Y0 + hi, 0], [-3.8, Y0 + hi, 0], color=AMBER, stroke_width=2.3))
                    grp.add(DashedLine([XV, Y0 + hi, 0], [xi, Y0 + hi, 0], color=AMBER, stroke_width=1.7, stroke_opacity=0.8))

            return grp

        def build_hud():
            u_fac = u_trk.get_value()
            if mode_flag["parallel"] or abs(u_fac - 1.0) < 0.03:
                line1 = "u = 1.00 f   |   v = infinity   |   rays leave parallel"
                line2 = "Regime 4: Headlight / Collimator (no finite image)"
                col = AMBER
            else:
                v_fac = u_fac / (u_fac - 1.0)
                m = -v_fac / u_fac
                line1 = f"u = {u_fac:.2f} f   |   v = {v_fac:+.2f} f   |   m = {m:+.2f}x"
                if u_fac > 2.04:
                    line2 = "Regime 1 (u > 2f): Real, Inverted, Diminished"
                    col = BLUE
                elif u_fac >= 1.96:
                    line2 = "Regime 2 (u = 2f): Real, Inverted, Same Size (1:1)"
                    col = GREEN
                elif u_fac > 1.03:
                    line2 = "Regime 3 (f < u < 2f): Real, Inverted, Enlarged"
                    col = CYAN
                else:
                    line2 = "Regime 5 (0 < u < f): Virtual, Upright, Enlarged (Dentist's Mirror)"
                    col = GREEN
            t1 = T(line1, 14.5, TXT, MONO)
            t2 = T(line2, 15.5, col, FONT, BOLD)
            box_txt = VGroup(t2, t1).arrange(DOWN, buff=0.10)
            bg = RoundedRectangle(
                width=9.2, height=0.86, corner_radius=0.10,
                color=GREY, stroke_opacity=0.38, fill_color=BG, fill_opacity=0.92, stroke_width=1.3
            )
            return VGroup(bg, box_txt.move_to(bg)).move_to([0.0, 2.55, 0])

        diagram = always_redraw(build_diagram)
        hud = always_redraw(build_hud)
        self.add(diagram, hud)
        self.wait(1.1)

        # Sweep 1: u = 3.0f -> 2.0f (1:1 point)
        self.play(u_trk.animate.set_value(2.0), run_time=2.2, rate_func=smooth)
        self.wait(1.0)

        # Sweep 2: u = 2.0f -> 1.48f (Real, Inverted, Enlarged — stays neatly inside frame!)
        self.play(u_trk.animate.set_value(1.48), run_time=2.0, rate_func=smooth)
        self.wait(1.1)

        # Stop dynamic updater cleanly before discrete jumps across u = f asymptote
        self.remove(diagram, hud)

        # Regime 4: u = f (parallel reflected rays — headlight / collimator)
        mode_flag["parallel"] = True
        u_trk.set_value(1.0)
        d4, h4 = build_diagram(), build_hud()
        self.play(FadeIn(d4), FadeIn(h4), run_time=0.45)
        self.wait(1.9)

        # Regime 5: u = 0.56f (Dentist's mirror — upright, magnified virtual image behind mirror!)
        self.play(FadeOut(d4), FadeOut(h4), run_time=0.30)
        mode_flag["parallel"] = False
        u_trk.set_value(0.56)
        d5, h5 = build_diagram(), build_hud()
        self.play(FadeIn(d5), FadeIn(h5), run_time=0.50)
        self.wait(2.4)
