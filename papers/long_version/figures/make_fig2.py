"""Fig. 2: system and threat model. Run from the repo root: python papers/long_version/figures/make_fig2.py
Writes papers/long_version/figures/fig2_system_threat_model.png (300 dpi) and .pdf. Colours follow analysis/plots.py (scenario slots)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

INK, MUTED, LINE = "#1f2933", "#52606d", "#9aa5b1"
BOX, BOX2 = "#f5f7fa", "#ffffff"
SLOTS = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300"]   # S1..S6, as in analysis/plots.py
TXT = ["white", "white", "white", INK, INK, "white"]
OUT = Path(__file__).parent

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7})
fig, ax = plt.subplots(figsize=(7.2, 4.9))
ax.set_xlim(0, 100)
ax.set_ylim(-5, 63.5)
ax.set_aspect("equal", adjustable="datalim")
ax.axis("off")


def box(x, y, w, h, text="", fc=BOX2, ec=LINE, lw=0.9, fs=6.2, pad=0.8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={pad}", fc=fc, ec=ec, lw=lw))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=INK, linespacing=1.25)


def badge(x, y, i):
    ax.add_patch(Circle((x, y), 2.1, fc=SLOTS[i], ec="white", lw=1.2, zorder=10))
    ax.text(x, y, f"S{i + 1}", ha="center", va="center", fontsize=6.3, fontweight="bold", color=TXT[i], zorder=11)


def arrow(x0, y0, x1, y1, color=INK, lw=1.2):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=9, lw=lw, color=color, zorder=5))


# --- fleet manager -------------------------------------------------------------------------------------
box(1, 17, 33, 43, fc=BOX, lw=1.2)
ax.text(17.5, 57.0, "Fleet manager (dispatcher)", ha="center", fontsize=7.8, fontweight="bold", color=INK)
box(3, 47.5, 29, 6.5, "Belief state\n(from status reports,\nnot ground truth)")
box(3, 40, 29, 6, "Allocation: nearest idle robot")
box(3, 32.5, 29, 6, "Prioritized space-time A* planner\n(shared reservation table)")
box(3, 18.5, 29, 12.5,
    "Defences\nheartbeat watchdog · task-mismatch\nroute monitor · replan / yield\nstall detector + rescue · move abort\n(no message authentication)",
    fs=5.6)
arrow(17.5, 47.5, 17.5, 46.2, MUTED, lw=0.8)
arrow(17.5, 40, 17.5, 38.7, MUTED, lw=0.8)

# --- channel -------------------------------------------------------------------------------------------
box(38, 22, 24, 33, fc="#eef3fb", ec="#a9c3e8", lw=1.0)
ax.text(50, 51.8, "Message channel", ha="center", fontsize=7.8, fontweight="bold", color=INK)
ax.text(50, 48.8, "baseline latency 1 tick", ha="center", fontsize=6.0, color=MUTED)
arrow(35, 42, 65, 42)                      # commands, manager -> robots
ax.text(46, 44.2, "commands, paths", ha="center", fontsize=6.4, color=INK)
arrow(65, 29, 35, 29)                      # status, robots -> manager
ax.text(46, 31.2, "status reports", ha="center", fontsize=6.4, color=INK)
ax.text(50, 25, "position, state, task,\nitem picked, blocked time", ha="center", va="center", fontsize=5.6, color=MUTED)

# --- robots --------------------------------------------------------------------------------------------
box(66, 17, 33, 43, fc=BOX, lw=1.2)
ax.text(82.5, 57.0, "Robot fleet (N = 4 to 20)", ha="center", fontsize=7.8, fontweight="bold", color=INK)
box(68, 47.5, 29, 6.5, "Perception, position estimate")
box(68, 38, 29, 7.5, "Path following + local safety layer\n(blocks occupied or swap moves,\nrejects malformed paths)", fs=5.9)
box(68, 28.5, 29, 7.5, "Actuation (motors)\nreports intent to move\neven if frozen", fs=5.9)
box(68, 19, 29, 7, "Rescue by contact\n(adjacent robot, 2 ticks)", fs=5.9)
arrow(82.5, 47.5, 82.5, 45.7, MUTED, lw=0.8)
arrow(82.5, 38, 82.5, 36.2, MUTED, lw=0.8)

# --- attack badges -------------------------------------------------------------------------------------
badge(33.5, 60, 4)     # S5 manager outage
badge(50, 55.5, 0)     # S1 channel
badge(57, 42, 3)       # S4 command injection on the command path
badge(57, 29, 1)       # S2 forged status on the status path
badge(98.6, 50.8, 2)   # S3 perception tampering
badge(98.6, 32.2, 5)    # S6 motion termination

# --- legend of scenarios -------------------------------------------------------------------------------
ax.text(1, 12.8, "Attack scenarios (each acts during a window with a start, a duration and a share of the robots)",
        fontsize=6.8, fontweight="bold", color=INK)
items = [
    (0, "Communication loss: drop or delay messages"),
    (1, "False status: 'available' or 'busy' reported wrongly"),
    (2, "Sensor manipulation: position noise, false stops"),
    (3, "Command injection: hijack, duplicate, forged reroute"),
    (4, "Manager outage: dispatcher takes no input"),
    (5, "Motion termination: motors killed, random or adaptive"),
]
for k, (i, t) in enumerate(items):
    col, row = divmod(k, 3)
    x = 3 + col * 50
    y = 8.6 - row * 4.2
    badge(x, y, i)
    ax.text(x + 3.2, y, t, va="center", fontsize=6.2, color=INK)
ax.text(1, -3.6, "Attacks act only through channel, status, perception and dispatcher hooks; the baseline code is unchanged.",
        fontsize=5.8, color=MUTED, style="italic")

fig.savefig(OUT / "fig2_system_threat_model.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(OUT / "fig2_system_threat_model.pdf", bbox_inches="tight", facecolor="white")
print("wrote", OUT / "fig2_system_threat_model.png")
