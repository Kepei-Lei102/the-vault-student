# Animation stack: Manim (the vault's standard).
# Every hash on screen is computed by version-control-lab.py's object store,
# the same function that matched real git byte for byte.
# Render:  manim -qk version-control-manim.py BranchesArePointers
# then copy the MP4 beside the card and delete media/ and __pycache__/.
"""Version Control - commits are snapshots, branches are pointers.

Ch 1  two commits on main; the branch label moves forward with each one
Ch 2  a new branch is a second label on the same commit: nothing is copied
Ch 3  work on both lines, then a merge: the merge base, a commit with two parents
Ch 4  change one full stop in the oldest commit: every later name changes
"""
import importlib.util
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("lab", HERE / "version-control-lab.py")
lab = importlib.util.module_from_spec(spec); spec.loader.exec_module(lab)

GREY = ManimColor("#888888"); BLUE = ManimColor("#2563eb"); GREEN = ManimColor("#059669")
AMBER = ManimColor("#f59e0b"); PURPLE = ManimColor("#7c3aed"); RED = ManimColor("#dc2626")
TXT = ManimColor("#cccccc")
FONT, MONO = "Helvetica Neue", "Menlo"

BASE = "# Pendulum lab\n\nMethod: time 10 swings.\n\nResult: T = 1.27 s at 40 cm.\n\nConclusion: T grows with length.\n"
# (name, parents, message, report text, row, x)
HISTORY = [
    ("c1", [], "First draft", BASE.replace("Result: T = 1.27 s at 40 cm.\n\n", ""), 0, -4.6),
    ("c2", ["c1"], "Add the result", BASE, 0, -2.0),
    ("p1", ["c2"], "Rewrite the conclusion", BASE.replace("grows with length", "grows like the square root of length"), 1, 0.6),
    ("c3", ["c2"], "Say how a period is timed", BASE.replace("10 swings.", "10 swings, divide by 10."), 0, 0.6),
    ("m", ["c3", "p1"], "Merge partner", BASE.replace("10 swings.", "10 swings, divide by 10.")
     .replace("grows with length", "grows like the square root of length"), 0, 3.2),
]


def hashes(first_message):
    st, ids = lab.Store(), {}
    for i, (name, parents, msg, text, row, x) in enumerate(HISTORY):
        tree = st.tree({"report.md": st.blob(text)})
        ids[name] = st.commit(tree, [ids[p] for p in parents], first_message if name == "c1" else msg,
                              1790000000 + 600 * i)
    return ids


def T(text, size, colour=TXT, font=FONT):
    return Text(text, font=font, font_size=size, color=colour)


class BranchesArePointers(Scene):
    def construct(self):
        self.camera.background_color = "#1e1e1e"
        ids = hashes("First draft")
        after = hashes("First draft.")
        pos = {n: np.array([x, -0.2 + 1.9 * row, 0]) for n, _, _, _, row, x in HISTORY}

        title = T("commits are snapshots, branches are pointers", 26, GREY).to_edge(UP, buff=0.25)
        self.play(FadeIn(title))
        cmd = T("", 22, AMBER, MONO).move_to([-3.5, 2.95, 0])
        caption = T("", 24).to_edge(DOWN, buff=0.45)
        self.add(cmd, caption)

        def say(command, text):
            new_cmd = T(command, 22, AMBER, MONO).move_to([-6.6, 2.95, 0], aligned_edge=LEFT)
            new_cap = T(text, 24).to_edge(DOWN, buff=0.45)
            return [Transform(cmd, new_cmd), Transform(caption, new_cap)]

        dots, labels, edges = {}, {}, []

        def commit(name, colour=PURPLE):
            d = Circle(radius=0.32, color=colour, fill_opacity=0.25, stroke_width=3).move_to(pos[name])
            h = T(ids[name][:7], 18, colour, MONO).next_to(d, RIGHT if name == "p1" else DOWN, buff=0.12)
            dots[name], labels[name] = d, h
            parents = next(p for n, p, *_ in HISTORY if n == name)
            arrows = [Arrow(d.get_center(), pos[p], buff=0.36, color=GREY, stroke_width=3,
                            max_tip_length_to_length_ratio=0.12) for p in parents]
            edges.extend(arrows)
            return [GrowFromCenter(d), FadeIn(h)] + [GrowArrow(a) for a in arrows]

        def tag(text, colour, at, side=UP):
            box = RoundedRectangle(corner_radius=0.08, width=0.35 + 0.16 * len(text), height=0.42, color=colour,
                                   fill_opacity=0.2, stroke_width=2)
            g = VGroup(box, T(text, 20, colour))
            g.next_to(dots[at], side, buff=0.18 if side is UP else 0.5)
            return g

        def head_at(t):
            return T("HEAD", 16, AMBER).next_to(t, LEFT, buff=0.12)

        # Ch 1
        self.play(*say("$ git commit -m \"First draft\"", "a commit is a snapshot of every file, named by a hash of its contents"),
                  *commit("c1"))
        main = tag("main", BLUE, "c1"); head = head_at(main)
        self.play(FadeIn(main), FadeIn(head)); self.wait(1.6)
        self.play(*say("$ git commit -m \"Add the result\"", "each commit names its parent; the branch label moves forward"),
                  *commit("c2"))
        self.play(main.animate.become(tag("main", BLUE, "c2")), head.animate.become(head_at(tag("main", BLUE, "c2"))))
        self.wait(1.6)

        # Ch 2
        partner = tag("partner", GREEN, "c2", DOWN)
        self.play(*say("$ git switch -c partner", "a new branch is one more label on the same commit: nothing is copied"),
                  FadeIn(partner), head.animate.become(head_at(partner)))
        self.wait(2.2)
        self.play(*say("$ git commit -m \"Rewrite the conclusion\"", "partner moves on; main stays where it was"),
                  *commit("p1", GREEN))
        self.play(partner.animate.become(tag("partner", GREEN, "p1")), head.animate.become(head_at(tag("partner", GREEN, "p1"))))
        self.wait(1.4)
        self.play(*say("$ git switch main", "switching branches moves HEAD and swaps the files in the folder"),
                  head.animate.become(head_at(main)))
        self.wait(1.0)
        self.play(*say("$ git commit -m \"Say how a period is timed\"", "two lines of work now share a past"),
                  *commit("c3", BLUE))
        main_c3 = tag("main", BLUE, "c3", DOWN)
        self.play(main.animate.become(main_c3), head.animate.become(head_at(main_c3)))
        self.wait(1.4)

        # Ch 3
        ring = dots["c2"].copy().set_stroke(AMBER, 7).set_fill(AMBER, 0.35)
        base_lbl = T("merge base", 20, AMBER).next_to(labels["c2"], DOWN, buff=0.15)
        self.play(*say("$ git merge partner", "first find the last commit both lines share: the merge base"),
                  Create(ring), FadeIn(base_lbl))
        self.wait(1.8)
        self.play(*say("$ git merge partner", "each side is compared with the base; a merge commit has two parents"),
                  *commit("m", PURPLE))
        main_m = tag("main", BLUE, "m", DOWN)
        self.play(main.animate.become(main_m), head.animate.become(head_at(main_m)), FadeOut(ring), FadeOut(base_lbl))
        self.wait(2.0)

        # Ch 4
        self.play(*say("change \"First draft\" to \"First draft.\"", "now change one full stop in the oldest commit message"))
        self.wait(0.8)
        for name in ("c1", "c2", "p1", "c3", "m"):
            new = T(after[name][:7], 18, RED, MONO).move_to(labels[name])
            self.play(Transform(labels[name], new), dots[name].animate.set_color(RED), run_time=0.55)
        self.play(*say("", "every later name changes too: the past cannot be quietly rewritten"))
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in self.mobjects])
        end = VGroup(T("a commit: a snapshot, named by the hash of its contents", 28, PURPLE),
                     T("a branch: a label that moves", 28, BLUE),
                     T("a merge: two parents, compared through their base", 28, AMBER)).arrange(DOWN, buff=0.45)
        for ln in end:
            self.play(FadeIn(ln), run_time=0.7); self.wait(0.9)
        self.wait(2)
