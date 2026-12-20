from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import brentq

# ==============================================================================
# PROJECTOR / PRESENTATION PLOT STYLING
# ==============================================================================

plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "font.size": 14,
    "axes.labelsize": 16,
    "xtick.labelsize": 14,
    "ytick.labelsize": 14,
    "legend.fontsize": 11.5,
    "lines.linewidth": 2.4,
    "lines.markersize": 6.5,
    "axes.linewidth": 1.3,
})

HC = 1239.84193       # eV * nm
KB_EV = 8.617333e-5   # eV / K


# ==============================================================================
# 1. HEAVY-HOLE / LIGHT-HOLE SPLITTING & BOLTZMANN RATIO
# ==============================================================================


def analyze_hh_lh(df, main_name, shoulder_name, label, min_amp=35.0):
    sub_hh = df[df["peak_name"] == main_name].set_index("s_index")
    sub_lh = df[df["peak_name"] == shoulder_name].set_index("s_index")

    common = sub_hh.index.intersection(sub_lh.index)
    hh = sub_hh.loc[common].copy()
    lh = sub_lh.loc[common].copy()

    valid = (
        (hh["amplitude_raw"] >= min_amp)
        & (lh["amplitude_raw"] >= min_amp)
        & (hh["center_err_nm"] <= 0.35)
        & (lh["center_err_nm"] <= 0.80)
        & (lh["area_norm"] > 0)
        & (hh["area_norm"] > 0)
    )
    hh = hh[valid].sort_values("temp_K")
    lh = lh[valid].sort_values("temp_K")

    if len(hh) < 6:
        print(f"[Warning] Not enough valid HH/LH points for {label} ({len(hh)} pts).")
        return None

    T = hh["temp_K"].values
    dE_meV = (lh["energy_eV"].values - hh["energy_eV"].values) * 1000.0
    sig_E_hh = (HC / (hh["center_nm"].values ** 2)) * hh["center_err_nm"].values * 1000.0
    sig_E_lh = (HC / (lh["center_nm"].values ** 2)) * lh["center_err_nm"].values * 1000.0
    sig_dE_meV = np.sqrt(sig_E_hh**2 + sig_E_lh**2)

    w = 1.0 / np.maximum(sig_dE_meV, 0.2) ** 2
    dE_spec_mean = float(np.sum(w * dE_meV) / np.sum(w))
    dE_spec_std = float(np.std(dE_meV))

    ratio_area = lh["area_norm"].values / hh["area_norm"].values
    ratio_amp = lh["amplitude_norm"].values / hh["amplitude_norm"].values
    inv_kBT_meV = 1.0 / (KB_EV * T * 1000.0)

    ln_ratio = np.log(ratio_area)
    slope, intercept = np.polyfit(inv_kBT_meV, ln_ratio, 1)
    dE_arrh_meV = float(-slope)
    C_prefactor = float(np.exp(intercept))

    y_fit = slope * inv_kBT_meV + intercept
    ss_res = np.sum((ln_ratio - y_fit) ** 2)
    ss_tot = np.sum((ln_ratio - np.mean(ln_ratio)) ** 2)
    r2_arrh = float(1.0 - ss_res / ss_tot)
    s2 = ss_res / (len(T) - 2)
    slope_err = float(np.sqrt(s2 / np.sum((inv_kBT_meV - np.mean(inv_kBT_meV)) ** 2)))
    slope_amp, intercept_amp = np.polyfit(inv_kBT_meV, np.log(ratio_amp), 1)

    hit_info = ""
    if "hit_bound" in hh.columns:
        hit_info = (
            f" | hit_bound: HH={int(hh['hit_bound'].sum())}, "
            f"LH={int(lh['hit_bound'].sum())}"
        )

    print("=" * 72)
    print(f" HH / LH SPLITTING — {label} ({len(hh)} spectra{hit_info})")
    print("=" * 72)
    print(f"Spectroscopic Splitting dE_spec   = {dE_spec_mean:.2f} ± {dE_spec_std:.2f} meV")
    print(
        f"Arrhenius Activation (Area Ratio) = {dE_arrh_meV:.2f} ± {slope_err:.2f} meV "
        f"(C = {C_prefactor:.2f}, R² = {r2_arrh:.4f})"
    )
    print(
        f"Arrhenius Activation (Amp Ratio)  = {-slope_amp:.2f} meV "
        f"(C = {np.exp(intercept_amp):.2f})"
    )

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.5, 5.6))

    ax1.errorbar(
        T,
        dE_meV,
        yerr=sig_dE_meV,
        fmt="o",
        markersize=6,
        color="#1f77b4",
        ecolor="black",
        elinewidth=1.2,
        capsize=2.8,
        label=rf"{label}: $E_{{\mathrm{{LH}}}}(T) - E_{{\mathrm{{HH}}}}(T)$",
    )
    ax1.axhline(
        dE_spec_mean,
        color="#d62728",
        linestyle="--",
        lw=2.2,
        label=rf"Weighted mean = {dE_spec_mean:.2f} $\pm$ {dE_spec_std:.2f} meV",
    )
    ax1.set_xlabel(r"Temperature $T$ (K)")
    ax1.set_ylabel(r"HH–LH Splitting $\Delta E$ (meV)")
    y1_pad = max(2.5, float(np.max(sig_dE_meV)) + 1.5)
    ax1.set_ylim(float(np.min(dE_meV)) - y1_pad, float(np.max(dE_meV)) + y1_pad + 3.5)
    ax1.grid(True, linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", framealpha=0.95, edgecolor="#bbbbbb")

    ax2.plot(
        inv_kBT_meV,
        ln_ratio,
        "o",
        color="#2ca02c",
        markersize=6,
        label=r"Data: $\ln(I_{\mathrm{LH}} / I_{\mathrm{HH}})$",
    )
    x_line = np.linspace(inv_kBT_meV.min(), inv_kBT_meV.max(), 100)
    ax2.plot(
        x_line,
        slope * x_line + intercept,
        "-",
        color="black",
        lw=2.4,
        label=(
            rf"Fit: $\Delta E_{{\mathrm{{act}}}} = {dE_arrh_meV:.2f} \pm {slope_err:.2f}$ meV"
            "\n"
            rf"($C = {C_prefactor:.2f}$, $R^2 = {r2_arrh:.3f}$)"
        ),
    )
    ax2.set_xlabel(r"$1 / (k_B T)$ (meV$^{-1}$)")
    ax2.set_ylabel(r"$\ln(I_{\mathrm{LH}} / I_{\mathrm{HH}})$")
    ax2.grid(True, linestyle=":", alpha=0.55)
    ax2.legend(loc="upper right", framealpha=0.95, edgecolor="#bbbbbb")

    plt.tight_layout()
    plt.show()

    return dE_spec_mean, dE_arrh_meV


# ==============================================================================
# 2. FINITE QUANTUM WELL THICKNESS CHECK FOR GaAs QW
# ==============================================================================


def solve_finite_well_ground_state(Lz_nm, V0_eV, m_w, m_b):
    """Ground state energy E (eV) in a symmetric finite well of width Lz_nm."""
    C = 0.0380998  # hbar^2 / (2 * m0) in eV * nm^2

    def f(E):
        kw = np.sqrt(m_w * E / C)
        kb = np.sqrt(m_b * (V0_eV - E) / C)
        arg = 0.5 * kw * Lz_nm
        if arg >= 0.5 * np.pi:
            return np.inf
        return (kw / m_w) * np.tan(arg) - (kb / m_b)

    E_inf = (C / m_w) * (np.pi / Lz_nm) ** 2
    hi = min(V0_eV * 0.9999, E_inf * 0.9999)
    return brentq(f, 1e-6, hi)


def check_qw_thickness_model(x_Al=0.30):
    dEg = 1.155 * x_Al + 0.37 * x_Al**2
    Ve = 0.65 * dEg
    Vh = 0.35 * dEg
    me_w, me_b = 0.067, 0.067 + 0.083 * x_Al
    mhh_w, mhh_b = 0.35, 0.35 + 0.16 * x_Al
    mlh_w, mlh_b = 0.087, 0.087 + 0.063 * x_Al

    print("\n" + "=" * 72)
    print(f" FINITE WELL MODEL (GaAs / Al_{x_Al:.2f}Ga_{1-x_Al:.2f}As, 65:35 band offset)")
    print("=" * 72)
    print("  Lz (nm) | Bare E0_HH (eV) | Confinement (meV) | dE_LH-HH bare (meV)")
    print("-" * 72)
    for Lz in [4.0, 5.0, 6.0, 6.5, 7.0, 8.0]:
        Ee = solve_finite_well_ground_state(Lz, Ve, me_w, me_b)
        Ehh = solve_finite_well_ground_state(Lz, Vh, mhh_w, mhh_b)
        Elh = solve_finite_well_ground_state(Lz, Vh, mlh_w, mlh_b)
        conf_meV = (Ee + Ehh) * 1000.0
        dE_lh_hh = (Elh - Ehh) * 1000.0
        print(
            f"   {Lz:4.1f}   |     {1.519 + Ee + Ehh:.4f}      |      {conf_meV:6.1f}       |       {dE_lh_hh:5.1f}"
        )


if __name__ == "__main__":
    SCRIPT_DIR = Path(__file__).parent.resolve()
    df = pd.read_csv(SCRIPT_DIR / "tracked_peaks.csv")

    analyze_hh_lh(df, "GaAs 8nm (Main)", "GaAs 8nm (Shoulder)", "GaAs 8 nm QW")
    analyze_hh_lh(df, "InGaAs 8nm (Main)", "InGaAs (Shoulder)", "InGaAs 8 nm QW")
    check_qw_thickness_model(x_Al=0.30)