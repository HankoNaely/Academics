import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "font.size": 15,
    "axes.titlesize": 18,
    "axes.titleweight": "bold",
    "axes.labelsize": 16,
    "axes.linewidth": 1.5,
})

k = np.linspace(-1.80, 1.80, 400)
k_lh_qw = np.linspace(-1.35, 1.35, 400)

# Bulk parabolas (touch at k=0, E=0)
E_cb = 1.0 + 0.52 * k**2
E_hh = -0.16 * k**2
E_lh = -0.72 * k**2

# Quantum well subbands (vertical confinement ~ 1 / (m* Lz^2))
dE_e, dE_hh, dE_lh = 0.65, 0.22, 1.05
E_e1 = 1.0 + dE_e + 0.52 * k**2
E_hh1 = -dE_hh - 0.16 * k**2
E_lh1 = -dE_lh - 0.72 * k_lh_qw**2

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.4), sharey=True)

# ==============================================================================
# LEFT: BULK (3D)
# ==============================================================================
ax1.set_title("Bulk (3D)", pad=12)
ax1.plot(k, E_cb, color="#222222", lw=3.0)
ax1.plot(k, E_hh, color="#1f77b4", lw=3.2)
ax1.plot(k, E_lh, color="#ff7f0e", lw=3.2)

ax1.annotate(
    "", xy=(0, 0.03), xytext=(0, 0.97),
    arrowprops=dict(arrowstyle="<->", color="#2ca02c", lw=2.6),
)
ax1.text(0.10, 0.50, r"$E_g$", color="#2ca02c", fontsize=17, fontweight="bold", va="center")

ax1.text(1.38, 1.85, "CB", color="#222222", fontsize=16, fontweight="bold")
ax1.text(1.42, -0.15, r"HH (large $m^*$)", color="#1f77b4", fontsize=14, fontweight="bold", ha="center")
ax1.text(0.0, -1.65, r"LH (small $m^*$)", color="#ff7f0e", fontsize=14, fontweight="bold", ha="center")

# ==============================================================================
# RIGHT: QUANTUM WELL (2D)
# ==============================================================================
ax2.set_title("Quantum Well (2D)", pad=12)

# Faint dotted lines marking the bulk band edges
ax2.axhline(1.0, color="gray", ls=":", lw=1.5, alpha=0.7)
ax2.axhline(0.0, color="gray", ls=":", lw=1.5, alpha=0.7)

ax2.plot(k, E_e1, color="#222222", lw=3.0)
ax2.plot(k, E_hh1, color="#1f77b4", lw=3.2)
ax2.plot(k_lh_qw, E_lh1, color="#ff7f0e", lw=3.2)

ax2.text(1.32, 2.35, r"$e_1$", color="#222222", fontsize=16, fontweight="bold")
ax2.text(1.62, -0.45, r"$\mathrm{hh}_1$", color="#1f77b4", fontsize=16, fontweight="bold")
ax2.text(1.42, -2.25, r"$\mathrm{lh}_1$", color="#ff7f0e", fontsize=16, fontweight="bold")

# Optical transitions
ax2.annotate(
    "", xy=(-0.20, -dE_hh + 0.03), xytext=(-0.20, 1.0 + dE_e - 0.03),
    arrowprops=dict(arrowstyle="->", color="#1f77b4", lw=2.8),
)
ax2.text(-0.28, 0.65, r"$e_1\!\rightarrow\!\mathrm{hh}_1$", color="#1f77b4",
         fontsize=15, fontweight="bold", ha="right", va="center")

ax2.annotate(
    "", xy=(0.20, -dE_lh + 0.03), xytext=(0.20, 1.0 + dE_e - 0.03),
    arrowprops=dict(arrowstyle="->", color="#ff7f0e", lw=2.8),
)
ax2.text(0.28, 0.35, r"$e_1\!\rightarrow\!\mathrm{lh}_1$", color="#ff7f0e",
         fontsize=15, fontweight="bold", ha="left", va="center")

# HH-LH splitting bracket
ax2.plot([0.0, 1.05], [-dE_hh, -dE_hh], color="#d62728", ls="--", lw=1.5, alpha=0.75)
ax2.plot([0.0, 1.05], [-dE_lh, -dE_lh], color="#d62728", ls="--", lw=1.5, alpha=0.75)
ax2.annotate(
    "", xy=(0.98, -dE_lh), xytext=(0.98, -dE_hh),
    arrowprops=dict(arrowstyle="<->", color="#d62728", lw=2.4),
)
ax2.text(1.06, -0.5 * (dE_hh + dE_lh), r"$\Delta E_{\mathrm{HH\text{-}LH}}$",
         color="#d62728", fontsize=16, fontweight="bold", va="center")

# ==============================================================================
# CLEAN AXES FORMATTING
# ==============================================================================
for ax in (ax1, ax2):
    ax.axvline(0, color="#cccccc", lw=1.2, zorder=0)
    ax.set_xlim(-2.10, 2.10)
    ax.set_ylim(-2.50, 2.85)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_xlabel(r"In-plane momentum $k_\parallel$")

ax1.set_ylabel("Electron Energy $E$")

plt.tight_layout()
plt.show()