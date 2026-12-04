"""Figures for Version Control (vault style: #888 text, semantic colours,
transparent background, checked on light and dark).

    python3 version-control-figures.py            # writes the SVGs
    python3 version-control-figures.py --check    # also writes light and dark PNGs to /tmp

Every hash is computed by version-control-lab.py's object store, and every
bisect number is read from version-control-results.json.
Outputs: version-control-objects.svg, version-control-merge.svg, version-control-bisect.svg
"""
import importlib.util
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("lab", HERE / "version-control-lab.py")
lab = importlib.util.module_from_spec(spec); spec.loader.exec_module(lab)
R = json.loads((HERE / "version-control-results.json").read_text())

GREY, BLUE, PURPLE, GREEN, AMBER, RED, TEAL = "#888888", "#2563eb", "#7c3aed", "#059669", "#f59e0b", "#dc2626", "#0891b2"
RGBA = {BLUE: (0.15, 0.39, 0.92, 0.15), PURPLE: (0.49, 0.23, 0.93, 0.15), GREEN: (0.02, 0.59, 0.41, 0.15),
        AMBER: (0.96, 0.62, 0.04, 0.18), RED: (0.86, 0.15, 0.15, 0.15), TEAL: (0.03, 0.57, 0.70, 0.15)}
plt.rcParams.update({
    "text.color": GREY, "axes.edgecolor": GREY, "axes.labelcolor": GREY, "xtick.color": GREY, "ytick.color": GREY,
    "font.size": 11, "axes.titlesize": 12, "svg.fonttype": "none", "svg.hashsalt": "vault",
    "font.family": ["Helvetica Neue", "Arial", "sans-serif"], "axes.spines.top": False, "axes.spines.right": False,
    "axes.facecolor": "none", "legend.frameon": False, "legend.labelcolor": GREY,
})
CHECK = "--check" in sys.argv


def save(fig, name):
    fig.savefig(HERE / name, transparent=True, metadata={"Date": None})
    if CHECK:
        for tag, bg in (("light", "#ffffff"), ("dark", "#1e1e1e")):
            fig.savefig(f"/tmp/{Path(name).stem}-{tag}.png", facecolor=bg, dpi=110)
    plt.close(fig)


def box(ax, x, y, text, col, w=1.5, h=0.62, size=9.5, edge=None):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=RGBA[col], ec=edge or col, lw=2.2 if edge else 1.4))
    ax.text(x, y, text, ha="center", va="center", fontsize=size, color=col if col != AMBER else GREY)


def arrow(ax, a, b, col=GREY, lw=1.2, rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=11, color=col, lw=lw,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=2))


def fig_objects():
    st = lab.Store()                                         # in memory: names only, nothing written
    commits, parent = [], []
    setup_blob = st.blob("bob on a string\n")
    fig_tree = st.tree({"setup.txt": setup_blob})
    for files, msg, when in lab.DRAFTS:
        blobs = {n: st.blob(t) for n, t in files.items()}
        tree = st.tree({**blobs, "figures": (fig_tree,)})
        c = st.commit(tree, parent, msg, when)
        commits.append((c, tree, blobs, msg)); parent = [c]
    assert [c[0] for c in commits] == R["A"]["git"], "figure hashes must match the lab's real-git commits"

    fig, ax = plt.subplots(figsize=(10, 5.6))
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.02, top=0.9)
    ax.set_xlim(0, 10); ax.set_ylim(-0.35, 6.1); ax.axis("off")
    ax.set_title("Three commits, three snapshots: what is unchanged is stored once and pointed at again")
    xs = (1.7, 5.0, 8.3)
    blob_pos, blob_seen = {}, {}
    slots = iter((0.85, 2.45, 4.05, 5.65, 7.35))
    for i, (c, tree, blobs, msg) in enumerate(commits):
        box(ax, xs[i], 5.2, f"commit {c[:7]}\n“{msg if len(msg) < 22 else msg[:19] + '…'}”", PURPLE, w=2.35, h=0.8)
        box(ax, xs[i], 3.6, f"tree {tree[:7]}", TEAL, w=1.6)
        arrow(ax, (xs[i], 4.79), (xs[i], 3.92), PURPLE)
        if i:
            arrow(ax, (xs[i] - 1.18, 5.2), (xs[i - 1] + 1.18, 5.2), PURPLE)
            ax.text((xs[i] + xs[i - 1]) / 2, 5.38, "parent", ha="center", fontsize=9, color=PURPLE)
        for name in ("report.md", "data.csv"):
            b = blobs[name]
            if b not in blob_pos:
                blob_pos[b] = next(slots); blob_seen[b] = 0
            blob_seen[b] += 1
    for b, x in blob_pos.items():
        shared = blob_seen[b] > 1
        name = next(n for _, _, bl, _ in commits for n, v in bl.items() if v == b)
        box(ax, x, 1.75, f"blob {b[:7]}\n{name}", BLUE, w=1.45, h=0.72, edge=AMBER if shared else None)
    box(ax, 9.15, 1.75, f"tree {fig_tree[:7]}\nfigures/", TEAL, w=1.45, h=0.72, edge=AMBER)
    box(ax, 9.15, 0.35, f"blob {setup_blob[:7]}\nsetup.txt", BLUE, w=1.45, h=0.72)
    arrow(ax, (9.15, 1.39), (9.15, 0.71), TEAL)
    for i, (c, tree, blobs, msg) in enumerate(commits):
        for name in ("report.md", "data.csv"):
            x = blob_pos[blobs[name]]
            arrow(ax, (xs[i], 3.29), (x, 2.11), AMBER if blob_seen[blobs[name]] > 1 else TEAL)
        arrow(ax, (xs[i] + 0.8, 3.35), (9.15 - 0.45 + 0.3 * i, 2.11), AMBER)
    ax.text(0.15, 0.55, "amber: one stored object,\npointed to by more than one snapshot", fontsize=9.5, color=GREY,
            ha="left", va="center")
    ax.text(4.6, 0.5, "every name is the SHA-1 of the object's own bytes,\ncomputed here and identical to real git's",
            fontsize=9.5, color=GREY, ha="center", va="center")
    save(fig, "version-control-objects.svg")


def fig_merge():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.4), gridspec_kw={"width_ratios": [0.85, 1.15]})
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.03, top=0.88, wspace=0.05)
    for ax in (a, b):
        ax.axis("off")
    a.set_xlim(0, 5); a.set_ylim(0, 5)
    a.set_title("Where the two lines of work last agreed")
    pts = {"older": (0.5, 2.5), "base": (1.7, 2.5), "ours": (3.0, 3.8), "theirs": (3.0, 1.2), "merge": (4.3, 2.5)}
    cols = {"older": GREY, "base": AMBER, "ours": BLUE, "theirs": GREEN, "merge": PURPLE}
    for k, (x, y) in pts.items():
        a.add_patch(plt.Circle((x, y), 0.3, fc=RGBA.get(cols[k], (0.5, 0.5, 0.5, 0.15)), ec=cols[k], lw=2))
    for child, par in (("base", "older"), ("ours", "base"), ("theirs", "base"), ("merge", "ours"), ("merge", "theirs")):
        (x1, y1), (x0, y0) = pts[child], pts[par]
        d = math.hypot(x1 - x0, y1 - y0)
        arrow(a, (x1 - 0.3 * (x1 - x0) / d, y1 - 0.3 * (y1 - y0) / d), (x0 + 0.3 * (x1 - x0) / d, y0 + 0.3 * (y1 - y0) / d))
    a.text(1.7, 1.95, "merge base", ha="center", color=AMBER, fontsize=10)
    a.text(3.0, 4.3, "ours (my edit)", ha="center", color=BLUE, fontsize=10)
    a.text(3.0, 0.55, "theirs (partner's edit)", ha="center", color=GREEN, fontsize=10)
    a.text(4.3, 1.95, "merge", ha="center", color=PURPLE, fontsize=10)
    a.text(2.5, 0.0, "arrows point to the parent", ha="center", color=GREY, fontsize=9)

    b.set_xlim(0, 10); b.set_ylim(0, 6.3)
    b.set_title("One region of the file, compared with the base")
    heads = (("base", 0.7, AMBER), ("ours", 2.0, BLUE), ("theirs", 3.3, GREEN), ("merged", 4.6, PURPLE))
    for t, x, c in heads:
        b.text(x, 5.7, t, ha="center", color=c, fontsize=10.5, weight="bold")
    rows = (("A", "A", "A", "A", "nobody changed it", PURPLE),
            ("A", "B", "A", "B", "only ours changed it: take ours", PURPLE),
            ("A", "A", "C", "C", "only theirs changed it: take theirs", PURPLE),
            ("A", "B", "B", "B", "both made the same change: take it", PURPLE),
            ("A", "B", "C", "?", "different changes: a conflict for you", RED))
    for i, (x0, o, t, m, why, c) in enumerate(rows):
        y = 4.8 - 0.95 * i
        for val, x, col in ((x0, 0.7, AMBER), (o, 2.0, BLUE), (t, 3.3, GREEN)):
            changed = val != "A"
            b.add_patch(FancyBboxPatch((x - 0.45, y - 0.3), 0.9, 0.6, boxstyle="round,pad=0.02,rounding_size=0.06",
                                       fc=RGBA[col] if changed or col == AMBER else (0.5, 0.5, 0.5, 0.06), ec=col, lw=1.2))
            b.text(x, y, val, ha="center", va="center", color=col, fontsize=11)
        b.add_patch(FancyBboxPatch((4.15, y - 0.3), 0.9, 0.6,
                                   boxstyle="round,pad=0.02,rounding_size=0.06", fc=RGBA[c], ec=c, lw=1.4))
        b.text(4.6, y, m, ha="center", va="center", color=c, fontsize=11)
        b.text(5.3, y, why, ha="left", va="center", color=GREY if c != RED else RED, fontsize=9.5)
    save(fig, "version-control-merge.svg")


def fig_bisect():
    E = R["E"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.3), gridspec_kw={"width_ratios": [1, 1.2]})
    fig.subplots_adjust(left=0.07, right=0.98, bottom=0.14, top=0.86, wspace=0.25)
    ns = [r["commits"] for r in E["rows"]]
    for r in E["rows"]:
        a.plot([r["commits"]] * len(r["steps"]), r["steps"], "o", color=GREEN, ms=7, alpha=0.6)
    a.plot(ns, [math.log2(n) for n in ns], color=GREY, lw=1.2, ls="--", label="log₂ n")
    a.set_xscale("log", base=2)
    a.set_xticks(ns, [str(n) for n in ns])
    a.set_ylim(0, 14)
    a.set_xlabel("commits in the history"); a.set_ylabel("commits git had to test")
    a.set_title("Six hidden bugs per size, all found")
    a.legend(loc="upper left")
    a.text(4096, 12.9, "4096 commits: 12 tests\none at a time: up to 4095", ha="right", fontsize=9.5, color=GREEN)

    ex = E["example"]
    lo, hi, k = 0, 1023, 0
    b.set_title(f"One search: the bug hidden at commit {ex['bad']} of 1024")
    for line in ex["log"]:
        if line.startswith("# first bad"):
            break
        verdict = "good" if line.startswith("# good") else "bad"
        c = int(line.split()[-1][1:])
        if c in (0, 1023):
            continue
        k += 1
        b.plot([lo, hi], [k, k], color=GREY, lw=5, alpha=0.35, solid_capstyle="butt")
        b.plot(c, k, "o", color=GREEN if verdict == "good" else RED, ms=7)
        b.text(1060, k, f"test c{c}: {verdict}", va="center", fontsize=9, color=GREEN if verdict == "good" else RED)
        if verdict == "good":
            lo = c
        else:
            hi = c
    b.set_xlim(0, 1500); b.set_ylim(k + 1.3, 0.2)
    b.set_xticks([0, 256, 512, 768, 1024])
    b.set_xlabel("commit number (grey bar: where the bug can still be)")
    b.text(512, k + 0.95, f"after {k} tests: first bad commit c{hi}", fontsize=9.5, color=PURPLE, ha="center")
    b.spines["left"].set_visible(False); b.set_yticks([])
    save(fig, "version-control-bisect.svg")


if __name__ == "__main__":
    fig_objects()
    fig_merge()
    fig_bisect()
