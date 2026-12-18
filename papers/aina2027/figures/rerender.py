"""Column-width versions of three figures for the AINA-2027 paper (12.2 cm = 4.8 in text width, fonts 5.5-6.5 pt).
Run from the repository root:  python papers/aina2027/figures/rerender.py
Reads results/h1/main_v3.jsonl through the helpers of analysis/plots.py and analysis/figures.py (imported, not modified).
Writes retained_col, detect_col and map_col (PDF and 300 dpi PNG) into papers/aina2027/figures/."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
OUT = Path(__file__).resolve().parent

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle

from analysis import plots as P
from analysis import figures as F
from sim.config import DEFAULT_MAP, FLOW_REGION
from sim.world import Grid, shortest_path

W = 4.8            # inches, llncs text width 12.2 cm
LEFT = 1.50        # inches reserved for row labels
ROWH = 0.113       # inches per row unit


def base_style():
    P.style()
    plt.rcParams.update({"font.size": 6.2, "axes.labelsize": 6.2, "xtick.labelsize": 5.8, "ytick.labelsize": 5.8,
                         "axes.linewidth": 0.6, "xtick.major.width": 0.5, "xtick.major.size": 2.0,
                         "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white"})


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", pad_inches=0.03)
    fig.savefig(OUT / f"{name}.png", dpi=300, bbox_inches="tight", pad_inches=0.03)
    h = fig.get_size_inches()
    plt.close(fig)
    print("wrote", name)


def retained(rows):
    base_style()
    items = P.items_of(rows)
    sizes = sorted({r["n_robots"] for r in rows})
    pos, headers, ymax = P.layout_rows(items)
    H = ROWH * ymax + 0.85
    fig, ax = plt.subplots(figsize=(W, H))
    fig.subplots_adjust(left=LEFT / W, right=0.985, top=1 - 0.32 / H, bottom=0.42 / H)
    axw = W * (0.985 - LEFT / W)
    ax.set_ylim(ymax, -0.8)
    ax.set_yticks([pos[i] for i in items])
    ax.set_yticklabels([P.MODE_LABEL.get(i[1], i[1]) for i in items], fontsize=5.8)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="y", visible=False)
    name = dict(P.SCEN)
    for a, y in headers.items():
        ax.text(-(LEFT - 0.04) / axw, y, name.get(a, a), transform=ax.get_yaxis_transform(), ha="left", va="center",
                fontsize=6.4, fontweight="bold", color=P.INK)
    colors = dict(zip(sizes, P.ORDINAL[-len(sizes):]))
    for it in items:
        for k, n in enumerate(sizes):
            xs = [100 * r["tp_ratio"] for r in rows if (r["attack"], r["mode"] or "default") == it
                  and r["n_robots"] == n and r["tp_ratio"] is not None]
            if not xs:
                continue
            m, h = P.mean_ci(xs)
            y = pos[it] + (k - (len(sizes) - 1) / 2) * 0.27
            ax.plot([m - h, m + h], [y, y], color=colors[n], lw=0.8, solid_capstyle="round")
            ax.plot([m], [y], "o", ms=2.3, color=colors[n], mec="white", mew=0.3)
    ax.axvline(100, color=P.INK2, lw=0.7, ls=(0, (4, 3)))
    ax.text(100.8, ax.get_ylim()[1] + 0.05, "baseline = 100%", color=P.INK2, fontsize=5.5, ha="left", va="top")
    ax.set_xlabel("Throughput retained under attack (% of paired baseline; mean and 95% CI)")
    handles = [Line2D([], [], marker="o", ls="-", color=colors[n], mec="white", ms=3.5, lw=0.8, label=f"{n} robots")
               for n in sizes]
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.45, 1.0), frameon=False, fontsize=5.8,
              ncol=len(sizes), handlelength=1.4, columnspacing=1.2)
    save(fig, "retained_col")


def detect(rows):
    base_style()
    items = P.items_of(rows)
    pos, headers, ymax = P.layout_rows(items)
    H = ROWH * ymax + 0.75
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(W, H), sharey=True)
    fig.subplots_adjust(left=LEFT / W, right=0.985, wspace=0.07, top=1 - 0.05 / H, bottom=0.42 / H)
    a1w = a1.get_position().width * W
    a1.set_ylim(ymax, -0.8)
    a1.set_yticks([pos[i] for i in items])
    a1.set_yticklabels([P.MODE_LABEL.get(i[1], i[1]) for i in items], fontsize=5.8)
    name = dict(P.SCEN)
    for a, y in headers.items():
        a1.text(-(LEFT - 0.17) / a1w, y, name.get(a, a), transform=a1.get_yaxis_transform(), ha="left", va="center",
                fontsize=6.4, fontweight="bold", color=P.INK)
        a1.plot([-(LEFT - 0.09) / a1w], [y], marker="s", ms=3.6, color=P.SCEN_COLOR.get(a, P.MUTED),
                transform=a1.get_yaxis_transform(), clip_on=False)
    for ax in (a1, a2):
        ax.grid(axis="y", visible=False)
        ax.tick_params(axis="y", length=0)
    for it in items:
        rs = [r for r in rows if (r["attack"], r["mode"] or "default") == it]
        col = P.SCEN_COLOR.get(it[0], P.INK2)
        for ax, key, applicable in ((a1, "mttd", lambda r: "detect" in r["parts"]),
                                    (a2, "recovery_time", lambda r: True)):
            sub = [r for r in rs if applicable(r)]
            vals = [r[key] for r in sub if r[key] is not None]
            missing = len(sub) - len(vals)
            if vals and len(vals) >= 0.5 * len(sub):
                m, h = P.mean_ci(vals)
                ax.plot([max(0, m - h), m + h], [pos[it]] * 2, color=col, lw=0.9, solid_capstyle="round")
                ax.plot([m], [pos[it]], "o", ms=2.8, color=col, mec="white", mew=0.4)
            note = ("n/a" if not sub else (f"{missing}/{len(sub)} " + ("undetected" if key == "mttd" else "never recovered"))
                    if (missing or not sub) else "")
            if note:
                ax.text(0.99, pos[it] + 0.42, note, transform=ax.get_yaxis_transform(), ha="right", va="center",
                        fontsize=5.2, color=P.INK2)
    a1.set_xlabel("Detection time (ticks after attack start)", fontsize=5.8)
    a2.set_xlabel("Recovery time (ticks after attack end)", fontsize=5.8)
    a1.set_xlim(left=0)
    a2.set_xlim(left=0)
    save(fig, "detect_col")


def study_map():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 6.0, "axes.edgecolor": F.MUTED,
                         "axes.labelcolor": F.INK, "xtick.color": F.MUTED, "ytick.color": F.MUTED,
                         "xtick.labelsize": 5.5, "ytick.labelsize": 5.5, "axes.linewidth": 0.6,
                         "figure.facecolor": "white", "axes.facecolor": "white"})
    study = Grid.from_map_file(DEFAULT_MAP, FLOW_REGION)
    free_study = F._grid_array(study)
    x0, y0, x1, y1 = FLOW_REGION
    fig, ax = plt.subplots(figsize=(W, 2.15))
    ex0, ex1, ey0, ey1 = -0.5, x1 - 0.5, y1 - 0.5, -0.5
    crop = free_study[y0:y1, x0:x1]
    ax.imshow(np.where(crop, 1, 0), cmap=ListedColormap([F.SHELF, F.FREE]), interpolation="nearest", aspect="equal",
              extent=(ex0, ex1, ey0, ey1))
    ax.add_patch(Rectangle((2.5, -0.5), 20, y1, fc=F.DEPOT, ec="none", alpha=0.9, zorder=1))
    ax.imshow(np.where(crop, np.nan, 1.0), cmap=ListedColormap([F.SHELF]), interpolation="nearest", aspect="equal",
              extent=(ex0, ex1, ey0, ey1), zorder=2, vmin=0, vmax=1)
    stations = [(1, y) for y in range(1, y1, 6) if study.passable((1, y))][:6]
    ax.scatter([s[0] for s in stations], [s[1] for s in stations], marker="s", s=12, c=F.STATION, zorder=5,
               edgecolors="white", linewidths=0.5)
    for i, (sx, sy) in enumerate(stations, 1):
        ax.text(sx + 1.8, sy, f"P{i}", color=F.STATION, fontsize=5.6, va="center", fontweight="bold", zorder=6)
    pickup, drop = (80, 16), stations[2]
    path = shortest_path(study, pickup, drop)
    if path:
        ax.plot([p[0] for p in path], [p[1] for p in path], color=F.PATH, lw=0.9, zorder=4)
        ax.scatter([pickup[0]], [pickup[1]], marker="o", s=9, c=F.PATH, zorder=6, edgecolors="white", linewidths=0.5)
        ax.annotate("example pickup", pickup, xytext=(pickup[0] - 12, pickup[1] + 1.6), color=F.PATH, fontsize=5.6,
                    ha="right", va="center", zorder=8, bbox=dict(fc="white", ec="none", pad=0.8),
                    arrowprops=dict(arrowstyle="-", color=F.PATH, lw=0.4))
    ax.text(15.5, 23.0, "Depot\nrobot start cells\nand parking bays\n(3 ≤ x ≤ 22)", color="#1b4f72",
            fontsize=5.6, ha="center", va="center", zorder=6)
    ax.text(62, -2.6, "Storage aisles (x ≥ 27): pickup cells, one-cell-wide aisles", color=F.MUTED,
            fontsize=5.6, ha="center", va="center")
    ax.set_xlabel("x (cells)", fontsize=5.8, labelpad=1)
    ax.set_ylabel("y (cells)", fontsize=5.8, labelpad=1)
    ax.set_xlim(ex0, ex1)
    ax.set_ylim(ey0, -4.4)
    ax.set_yticks([0, 10, 20, 30])
    ax.grid(False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    handles = [Patch(fc=F.SHELF, label="Shelving"), Patch(fc=F.FREE, ec=F.MUTED, lw=0.4, label="Aisle"),
               Patch(fc=F.DEPOT, label="Depot"),
               Line2D([], [], marker="s", ls="", color=F.STATION, markeredgecolor="white", ms=3.5, label="Packing station"),
               Line2D([], [], color=F.PATH, lw=0.9, label="Example shortest path")]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.20), ncol=5, frameon=False, fontsize=5.6,
              handlelength=1.3, columnspacing=1.2)
    save(fig, "map_col")


if __name__ == "__main__":
    rows = P.load([str(ROOT / "results" / "h1" / "main_v3.jsonl")])
    retained(rows)
    detect(rows)
    study_map()
