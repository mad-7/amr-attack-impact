"""Fig. 1 (system and threat model) at the exact llncs text width: 4.8 in, text 5.3-6.5 pt, printed 1:1.
Run from the repository root: python papers/aina2027/figures/make_fig2_col.py. Writes fig1_col.pdf/png here.
(The 7.2 in version is papers/long_version/figures/make_fig2.py.) Colours follow analysis/plots.py (scenario slots)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

INK, MUTED, LINE = "#1f2933", "#52606d", "#9aa5b1"
BOX, BOX2 = "#f5f7fa", "#ffffff"
SLOTS = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300"]
TXT = ["white", "white", "white", INK, INK, "white"]
OUT = Path(__file__).parent

plt.rcParams.update({"pdf.fonttype": 42, "font.family": "DejaVu Sans", "font.size": 5.6})
fig = plt.figure(figsize=(4.8, 3.45))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 101.2)
ax.set_ylim(-8.2, 64.6)
ax.axis("off")


def box(x, y, w, h, text="", fc=BOX2, ec=LINE, lw=0.6, fs=5.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.8", fc=fc, ec=ec, lw=lw))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=INK, linespacing=1.2)


def badge(x, y, i):
    ax.add_patch(Circle((x, y), 2.5, fc=SLOTS[i], ec="white", lw=0.8, zorder=10))
    ax.text(x, y, f"S{i + 1}", ha="center", va="center", fontsize=5.4, fontweight="bold", color=TXT[i], zorder=11)


def arrow(x0, y0, x1, y1, color=INK, lw=0.9):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=6, lw=lw, color=color, zorder=5))


# fleet manager
box(1, 17, 33, 44, fc=BOX, lw=0.9)
ax.text(17.5, 58.3, "Fleet manager (dispatcher)", ha="center", fontsize=6.3, fontweight="bold", color=INK)
box(3, 47.5, 29, 6.5, "Belief state\n(from status reports)")
box(3, 40, 29, 6, "Nearest-idle allocation")
box(3, 32.5, 29, 6, "Prioritized A* planner")
box(3, 18.5, 29, 12.5, "Defences (7):\nwatchdog, task-mismatch,\nroute monitor, replan/yield,\nstall detector + rescue,\nmove abort; no authentication", fs=5.2)
arrow(17.5, 47.5, 17.5, 46.2, MUTED, lw=0.6)
arrow(17.5, 40, 17.5, 38.7, MUTED, lw=0.6)

# channel
box(38, 22, 24, 33, fc="#eef3fb", ec="#a9c3e8", lw=0.7)
ax.text(50, 52.0, "Message channel", ha="center", fontsize=6.3, fontweight="bold", color=INK)
ax.text(50, 49.0, "latency 1 tick", ha="center", fontsize=5.4, color=MUTED)
arrow(35, 42, 65, 42)
ax.text(46, 44.3, "commands, paths", ha="center", fontsize=5.8, color=INK)
arrow(65, 29, 35, 29)
ax.text(46, 31.3, "status reports", ha="center", fontsize=5.8, color=INK)
ax.text(50, 25, "position, state, task,\nitem, blocked time", ha="center", va="center", fontsize=5.2, color=MUTED)

# robots
box(66, 17, 33, 44, fc=BOX, lw=0.9)
ax.text(82.5, 58.3, "Robot fleet (N = 4 to 20)", ha="center", fontsize=6.3, fontweight="bold", color=INK)
box(68, 47.5, 29, 6.5, "Perception,\nposition estimate")
box(68, 37.5, 29, 8.5, "Path following +\nlocal safety layer\n(blocks occupied/swap moves)", fs=5.2)
box(68, 28.5, 29, 7.5, "Actuation (motors)\nreports intent to move\neven if frozen", fs=5.2)
box(68, 19, 29, 7, "Rescue by contact\n(adjacent robot, 2 ticks)", fs=5.2)
arrow(82.5, 47.5, 82.5, 46.2, MUTED, lw=0.6)
arrow(82.5, 37.5, 82.5, 36.2, MUTED, lw=0.6)

# attack badges
badge(33.5, 61, 4)
badge(50, 56.2, 0)
badge(57, 42, 3)
badge(57, 29, 1)
badge(98.2, 50.8, 2)
badge(98.2, 32.2, 5)

# legend
ax.text(1, 12.8, "Attack scenarios (each acts in a window with a start, a duration and a scope)", fontsize=5.9,
        fontweight="bold", color=INK)
items = [(0, "Communication loss: drop or delay messages"),
         (1, "False status: 'available' or 'busy' wrongly"),
         (2, "Sensor manipulation: noise, false stops"),
         (3, "Command injection: hijack, duplicate, reroute"),
         (4, "Manager outage: dispatcher takes no input"),
         (5, "Motion termination: motors killed")]
for k, (i, t) in enumerate(items):
    col, row = divmod(k, 3)
    x = 3.5 + col * 49
    y = 8.2 - row * 4.6
    badge(x, y, i)
    ax.text(x + 3.6, y, t, va="center", fontsize=5.4, color=INK)
ax.text(1, -6.6, "Attacks act only through channel, status, perception and dispatcher hooks.", fontsize=5.2,
        color=MUTED, style="italic")

fig.savefig(OUT / "fig1_col.pdf", pad_inches=0.02, facecolor="white")
fig.savefig(OUT / "fig1_col.png", dpi=300, pad_inches=0.02, facecolor="white")
print("wrote fig1_col")
