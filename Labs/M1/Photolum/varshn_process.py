from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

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
    "legend.fontsize": 11,
    "lines.linewidth": 2.5,
    "lines.markersize": 6.5,
    "axes.linewidth": 1.3,
})

# ==============================================================================
# 1. THEORETICAL MODEL PARAMETERS (BANDGAP + EXCITON / LOCALIZATION TERMS)
# ==============================================================================

THEORY_PARAMS = {
    "GaAs 5nm QW": {
        "E0": 1.519 + 0.0930,  # 1.6120 eV (bare gap + confinement, x=0.32)
        "alpha": 5.405e-4,
        "beta": 204.0,
        "Eb_meV": 9.9,         # Greene et al. (1984)
        "Eb_err_meV": 0.7,
        "Eloc_meV": 0.0,
        "free_carrier_corr": False,
        "label": "GaAs 5 nm QW",
        "color": "#ff7f0e",
        "marker": "^",
        "min_amp_raw": 40.0,
        "max_err_nm": 1.60,
        "min_rel_norm": 0.008,
    },
    "GaAs 8nm (Main)": {
        "E0": 1.519 + 0.0495,  # 1.5685 eV (bare gap + confinement, x=0.32)
        "alpha": 5.405e-4,
        "beta": 204.0,
        "Eb_meV": 8.7,         # Greene et al. (1984)
        "Eb_err_meV": 0.5,
        "Eloc_meV": 0.0,
        "free_carrier_corr": False,
        "label": "GaAs 8 nm QW",
        "color": "#1f77b4",
        "marker": "o",
        "min_amp_raw": 85.0,
        "max_err_nm": 0.30,
        "min_rel_norm": 0.015,
    },
    "GaAs Bulk": {
        "E0": 1.5190,          # Pure bulk GaAs bare gap (x=0)
        "alpha": 5.405e-4,
        "beta": 204.0,
        "Eb_meV": 0.0,
        "Eb_err_meV": 0.0,
        "Eloc_meV": 0.0,
        "free_carrier_corr": False,
        "use_emg_edge": True,  # Uses unconvolved band edge mu0 directly (Option A)
        "label": "GaAs Bulk",
        "color": "#d62728",
        "marker": "s",
        "min_amp_raw": 85.0,
        "max_err_nm": 0.30,
        "min_rel_norm": 0.015,
    },
    "InGaAs 8nm (Main)": {
        "E0": 1.4533 + 0.0248, # 1.4781 eV (unstrained bare gap + confinement, x=0.043)
        "alpha": 5.405e-4,
        "beta": 204.0,
        "Eb_meV": 7.5,         # Joyce et al. (1988) / Loehr & Singh (1990)
        "Eb_err_meV": 0.5,
        "Eloc_meV": 0.0,
        "free_carrier_corr": False,
        "label": "InGaAs 8 nm QW",
        "color": "#9467bd",
        "marker": "D",
        "min_amp_raw": 85.0,
        "max_err_nm": 0.30,
        "min_rel_norm": 0.015,
    },
    "AlGaAs Barrier (Main)": {
        "E0": 1.519 + 1.155 * 0.32 + 0.37 * (0.32**2),  # 1.9265 eV (nominal x=0.32)
        "alpha": 5.405e-4,
        "beta": 204.0,
        "Eb_meV": 5.0,         # Schubert et al. (1984)
        "Eb_err_meV": 0.5,
        "Eloc_meV": 2.5,       # Schubert et al. (1984)
        "Eloc_err_meV": 0.8,
        "free_carrier_corr": False,
        "fix_beta": True,      # Fixed beta=204 K due to short T range
        "label": "AlGaAs Barrier",
        "color": "#2ca02c",
        "marker": "v",
        "min_amp_raw": 85.0,
        "max_err_nm": 0.40,
        "min_rel_norm": 0.015,
    },
}

# ==============================================================================
# 2. CONSTANTS, VARSHNI MODEL & UNCERTAINTIES
# ==============================================================================

HC = 1239.84193       # eV * nm
KB_EV = 8.617333e-5   # eV / K
DELTA_LAMBDA = 0.5    # nm (spectrometer uncertainty)
DELTA_T = 1.0         # K  (thermocouple uncertainty ±1°C)
T_ANCHOR_K = 82.15    # Reference temperature for collapsed shift plot


def varshni_model(T, E0, alpha, beta):
    return E0 - (alpha * T**2) / (T + beta)


def varshni_derivative_dT(T, alpha, beta):
    """Derivative dE/dT used to propagate temperature uncertainty delta_T."""
    return -alpha * (T**2 + 2 * beta * T) / ((T + beta) ** 2)


# ==============================================================================
# 3. PEAK-BY-PEAK VARSHNI ANALYSIS
# ==============================================================================


def analyze_peak_varshni(df, peak_name, theo_cfg, show_plot=True):
    peak_df = df[df["peak_name"] == peak_name]
    if peak_df.empty:
        return None
    max_norm = peak_df["amplitude_norm"].max()

    amp_min = theo_cfg.get("min_amp_raw", 85.0)
    max_err_nm = theo_cfg.get("max_err_nm", 0.35)
    min_rel_norm = theo_cfg.get("min_rel_norm", 0.015)
    fix_beta = theo_cfg.get("fix_beta", False)

    sub = peak_df[
        (peak_df["amplitude_raw"] >= amp_min)
        & (peak_df["amplitude_norm"] >= min_rel_norm * max_norm)
        & (peak_df["center_err_nm"] <= max_err_nm)
    ].copy()
    sub = sub.sort_values("temp_K")

    if len(sub) < 6:
        print(
            f"[Warning] Not enough valid points for '{peak_name}' ({len(sub)} points)."
        )
        return None

    T_exp = sub["temp_K"].values

    # Option A: for bulk GaAs, use unconvolved band edge mu0 (separates thermal tail)
    use_emg_edge = theo_cfg.get("use_emg_edge", False) and ("emg_band_edge_nm" in sub.columns)
    if use_emg_edge and sub["emg_band_edge_nm"].notna().all():
        lambda_exp = sub["emg_band_edge_nm"].values
    else:
        lambda_exp = sub["center_nm"].values

    E_raw = HC / lambda_exp

    # Exciton binding & localization energy included in the transition-to-gap model
    eb_eV = theo_cfg.get("Eb_meV", 0.0) / 1000.0
    eloc_eV = theo_cfg.get("Eloc_meV", 0.0) / 1000.0
    thermal_eV = (
        0.5 * KB_EV * T_exp if theo_cfg.get("free_carrier_corr", False) else 0.0
    )

    E_gap = E_raw + eb_eV + eloc_eV - thermal_eV

    # Propagate uncertainties (spectrometer + fit covariance + T + Eb/Eloc)
    delta_lambda_tot = np.sqrt(
        DELTA_LAMBDA**2 + sub["center_err_nm"].values ** 2
    )
    sigma_E_lambda = (HC / (lambda_exp**2)) * delta_lambda_tot
    dE_dT = varshni_derivative_dT(T_exp, theo_cfg["alpha"], theo_cfg["beta"])
    sigma_E_T = np.abs(dE_dT) * DELTA_T
    sigma_Eb = theo_cfg.get("Eb_err_meV", 0.0) / 1000.0
    sigma_Eloc = theo_cfg.get("Eloc_err_meV", 0.0) / 1000.0

    sigma_E_tot = np.sqrt(
        sigma_E_lambda**2 + sigma_E_T**2 + sigma_Eb**2 + sigma_Eloc**2
    )

    # --- VARSHNI FIT ---
    try:
        if fix_beta:
            beta_fixed = theo_cfg["beta"]
            p0 = [E_gap[0] + 0.013, theo_cfg["alpha"]]
            bounds = ([1.0, 1e-5], [2.5, 2e-3])

            popt_2, pcov_2 = curve_fit(
                lambda T, E0, alpha: varshni_model(T, E0, alpha, beta_fixed),
                T_exp,
                E_gap,
                p0=p0,
                sigma=sigma_E_tot,
                absolute_sigma=True,
                bounds=bounds,
                maxfev=20000,
            )
            E0_fit, alpha_fit = popt_2
            beta_fit = beta_fixed
            dE0, dalpha = np.sqrt(np.diag(pcov_2))
            dbeta = 0.0
            n_params = 2
        else:
            p0 = [E_gap[0] + 0.013, theo_cfg["alpha"], theo_cfg["beta"]]
            bounds = ([1.0, 1e-5, 30.0], [2.5, 2e-3, 600.0])

            popt, pcov = curve_fit(
                varshni_model,
                T_exp,
                E_gap,
                p0=p0,
                sigma=sigma_E_tot,
                absolute_sigma=True,
                bounds=bounds,
                maxfev=20000,
            )
            E0_fit, alpha_fit, beta_fit = popt
            dE0, dalpha, dbeta = np.sqrt(np.diag(pcov))
            n_params = 3
    except Exception as e:
        print(f"Fit failed for {peak_name}: {e}")
        return None

    # Predictions & Metrics
    E_pred_fit = varshni_model(T_exp, E0_fit, alpha_fit, beta_fit)
    E_theo_vals = varshni_model(
        T_exp, theo_cfg["E0"], theo_cfg["alpha"], theo_cfg["beta"]
    )

    SS_res = np.sum((E_gap - E_pred_fit) ** 2)
    SS_tot = np.sum((E_gap - np.mean(E_gap)) ** 2)
    R2 = 1.0 - (SS_res / SS_tot)

    rmse_fit_meV = np.sqrt(np.mean((E_gap - E_pred_fit) ** 2)) * 1000.0
    rmse_theo_meV = np.sqrt(np.mean((E_gap - E_theo_vals) ** 2)) * 1000.0
    mean_bias_theo_meV = np.mean(E_gap - E_theo_vals) * 1000.0
    chi2_red = np.sum(((E_gap - E_pred_fit) / sigma_E_tot) ** 2) / (
        len(T_exp) - n_params
    )

    beta_str = (
        f"{beta_fit:.1f} K (fixed)"
        if fix_beta
        else f"{beta_fit:.1f} ± {dbeta:.1f} K"
    )

    print("=" * 70)
    print(f" VARSHNI FIT: {theo_cfg['label']} ({len(T_exp)}/{len(peak_df)} pts)")
    print("=" * 70)
    print(
        f"E0      = {E0_fit:.4f} ± {dE0:.4f} eV      (Theory: {theo_cfg['E0']:.4f} eV)"
    )
    print(
        f"alpha   = {alpha_fit:.2e} ± {dalpha:.2e} eV/K  (Theory: {theo_cfg['alpha']:.2e})"
    )
    print(
        f"beta    = {beta_str:25s} (Theory: {theo_cfg['beta']:.1f} K)"
    )
    print("-" * 70)
    print(f"R²                         = {R2:.5f}")
    print(f"Reduced Chi²               = {chi2_red:.2f}")
    print(f"RMSE (vs Fit)              = {rmse_fit_meV:.2f} meV")
    print(f"RMSE (vs Theory)           = {rmse_theo_meV:.2f} meV")
    print(f"Mean Offset (Exp - Theory) = {mean_bias_theo_meV:+.2f} meV")

    residuals_meV = (E_gap - E_pred_fit) * 1000.0

    if show_plot:
        T_grid = np.linspace(min(70, T_exp.min() - 5), T_exp.max() + 10, 250)
        E_fit_curve = varshni_model(T_grid, E0_fit, alpha_fit, beta_fit)
        E_theo_curve = varshni_model(
            T_grid, theo_cfg["E0"], theo_cfg["alpha"], theo_cfg["beta"]
        )

        fig, (ax_main, ax_res) = plt.subplots(
            2,
            1,
            figsize=(9.5, 6.8),
            sharex=True,
            gridspec_kw={"height_ratios": [3, 1], "hspace": 0.08},
        )

        ax_main.errorbar(
            T_exp,
            E_gap,
            yerr=sigma_E_tot,
            fmt="o",
            markersize=6,
            color="#d62728",
            ecolor="black",
            elinewidth=1.3,
            capsize=3,
            label=theo_cfg["label"],
        )
        beta_leg = (
            f"\\beta={beta_fit:.0f}\\,\\mathrm{{K\\,(fixed)}}"
            if fix_beta
            else f"\\beta={beta_fit:.0f}\\,\\mathrm{{K}}"
        )
        ax_main.plot(
            T_grid,
            E_fit_curve,
            color="#1f77b4",
            lw=2.6,
            label=f"Varshni Fit ($\\alpha={alpha_fit*1e4:.2f}\\times 10^{{-4}}$, ${beta_leg}$)",
        )
        ax_main.plot(
            T_grid,
            E_theo_curve,
            "--",
            color="gray",
            lw=2.2,
            alpha=0.9,
            label=f"Reference ($E_0={theo_cfg['E0']:.4f}$ eV)",
        )

        delta_e0_sign = "+" if mean_bias_theo_meV >= 0 else ""
        stats_text = (
            f"$R^2 = {R2:.5f}$  ($\\chi^2_{{\\nu}} = {chi2_red:.2f}$)\n"
            f"RMSE (fit) = {rmse_fit_meV:.2f} meV\n"
            f"RMSE (ref) = {rmse_theo_meV:.2f} meV\n"
            f"$\\Delta E_0$      = {delta_e0_sign}{mean_bias_theo_meV:.2f} meV"
        )
        ax_main.text(
            0.03,
            0.06,
            stats_text,
            transform=ax_main.transAxes,
            fontsize=12.5,
            verticalalignment="bottom",
            bbox=dict(
                boxstyle="round,pad=0.45",
                facecolor="white",
                edgecolor="#bbbbbb",
                alpha=0.92,
            ),
        )

        ax_main.set_ylabel("Bandgap Energy $E_g$ (eV)")
        ax_main.grid(True, linestyle=":", alpha=0.55)
        ax_main.legend(loc="upper right", framealpha=0.92)
        plt.setp(ax_main.get_xticklabels(), visible=False)

        ax_res.axhline(0, color="black", linestyle="--", lw=1.4)
        ax_res.errorbar(
            T_exp,
            residuals_meV,
            yerr=sigma_E_tot * 1000.0,
            fmt="s",
            markersize=5,
            color="#1f77b4",
            ecolor="black",
            elinewidth=1.2,
            capsize=2.5,
        )
        ax_res.set_xlabel("Temperature $T$ (K)")
        ax_res.set_ylabel("Residuals\n(meV)")
        ax_res.grid(True, linestyle=":", alpha=0.55)

        fig.subplots_adjust(left=0.14, right=0.97, top=0.96, bottom=0.12)
        plt.show()

    summary_row = {
        "Peak": theo_cfg["label"],
        "N_pts": len(T_exp),
        "E0_fit_eV": E0_fit,
        "E0_theo_eV": theo_cfg["E0"],
        "alpha_fit": alpha_fit,
        "beta_fit_K": beta_fit,
        "R2": R2,
        "RMSE_fit_meV": rmse_fit_meV,
        "RMSE_theo_meV": rmse_theo_meV,
        "Bias_meV": mean_bias_theo_meV,
    }
    plot_payload = {
        "key": peak_name,
        "label": theo_cfg["label"],
        "color": theo_cfg.get("color", "#1f77b4"),
        "marker": theo_cfg.get("marker", "o"),
        "T_exp": T_exp,
        "E_gap": E_gap,
        "sigma_E_tot": sigma_E_tot,
        "E0_fit": E0_fit,
        "alpha_fit": alpha_fit,
        "beta_fit": beta_fit,
        "E0_theo": theo_cfg["E0"],
        "alpha_theo": theo_cfg["alpha"],
        "beta_theo": theo_cfg["beta"],
        "residuals_meV": residuals_meV,
        "RMSE_fit_meV": rmse_fit_meV,
        "Bias_meV": mean_bias_theo_meV,
        "R2": R2,
    }
    return summary_row, plot_payload


# ==============================================================================
# 4. PRESENTATION DOUBLE-PANEL SUMMARY SLIDE
# ==============================================================================


def plot_varshni_presentation_slide(plot_records):
    """Generates a projector-ready 2-panel summary figure (no titles):
    - Left: Heterostructure E_g(T) ladder with broken y-axis for AlGaAs
            Shows BOTH fitted curves (solid) AND textbook reference (dashed)
            Legend shows Delta E0 physical offset directly!
    - Right: 82 K-anchored shift dE(T) = E_g(T) - E_g(82 K) + Residuals
             Legend explicitly labels (RMSE = ... meV)
    """
    if not plot_records:
        return

    fig = plt.figure(figsize=(15.8, 6.8), dpi=150)
    outer = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.05], wspace=0.28)

    # Top-left strip has extra height so the higher AlGaAs theoretical curve has headroom
    left_gs = outer[0].subgridspec(2, 1, height_ratios=[1.3, 3.8], hspace=0.08)
    ax_lt = fig.add_subplot(left_gs[0])
    ax_lb = fig.add_subplot(left_gs[1], sharex=ax_lt)

    right_gs = outer[1].subgridspec(2, 1, height_ratios=[3.2, 1.3], hspace=0.08)
    ax_rt = fig.add_subplot(right_gs[0])
    ax_rb = fig.add_subplot(right_gs[1], sharex=ax_rt)

    algaas_recs = [r for r in plot_records if "AlGaAs" in r["key"]]
    lower_recs = [r for r in plot_records if "AlGaAs" not in r["key"]]

    # Top-left strip: AlGaAs Barrier
    for r in algaas_recs:
        T_grid = np.linspace(r["T_exp"].min() - 5, r["T_exp"].max() + 5, 100)
        E_fit = varshni_model(T_grid, r["E0_fit"], r["alpha_fit"], r["beta_fit"])
        E_theo = varshni_model(T_grid, r["E0_theo"], r["alpha_theo"], r["beta_theo"])

        d_sign = "+" if r["Bias_meV"] >= 0 else ""
        lbl = f"{r['label']} ($\\Delta E_0 = {d_sign}{r['Bias_meV']:.1f}$ meV)"

        ax_lt.plot(T_grid, E_theo, "--", color=r["color"], lw=1.8, alpha=0.55, zorder=1)
        ax_lt.plot(T_grid, E_fit, "-", color=r["color"], lw=2.4, alpha=0.9, zorder=2)
        ax_lt.plot(
            r["T_exp"],
            r["E_gap"],
            marker=r["marker"],
            linestyle="none",
            markersize=6.5,
            color=r["color"],
            label=lbl,
            zorder=3,
        )

    # Bottom-left panel: QWs and Bulk GaAs
    for r in lower_recs:
        T_grid = np.linspace(r["T_exp"].min() - 5, r["T_exp"].max() + 5, 200)
        E_fit = varshni_model(T_grid, r["E0_fit"], r["alpha_fit"], r["beta_fit"])
        E_theo = varshni_model(T_grid, r["E0_theo"], r["alpha_theo"], r["beta_theo"])

        d_sign = "+" if r["Bias_meV"] >= 0 else ""
        lbl = f"{r['label']} ($\\Delta E_0 = {d_sign}{r['Bias_meV']:.1f}$ meV)"

        ax_lb.plot(T_grid, E_theo, "--", color=r["color"], lw=1.8, alpha=0.55, zorder=1)
        ax_lb.plot(T_grid, E_fit, "-", color=r["color"], lw=2.4, alpha=0.9, zorder=2)
        ax_lb.plot(
            r["T_exp"],
            r["E_gap"],
            marker=r["marker"],
            linestyle="none",
            markersize=6.0,
            color=r["color"],
            label=lbl,
            zorder=3,
        )

    ax_lt.set_xlim(72, 295)
    if algaas_recs:
        all_al_data = np.concatenate([r["E_gap"] for r in algaas_recs])
        all_al_theo = np.concatenate([
            varshni_model(r["T_exp"], r["E0_theo"], r["alpha_theo"], r["beta_theo"])
            for r in algaas_recs
        ])
        y_min_al = min(all_al_data.min(), all_al_theo.min()) - 0.012
        y_max_al = max(all_al_data.max(), all_al_theo.max()) + 0.015
        ax_lt.set_ylim(y_min_al, y_max_al)

    if lower_recs:
        all_lo = np.concatenate([r["E_gap"] for r in lower_recs])
        ax_lb.set_ylim(all_lo.min() - 0.025, all_lo.max() + 0.095)

    ax_lt.spines["bottom"].set_visible(False)
    ax_lb.spines["top"].set_visible(False)
    ax_lt.tick_params(axis="x", which="both", bottom=False, labelbottom=False)
    ax_lt.grid(True, linestyle=":", alpha=0.55)
    ax_lb.grid(True, linestyle=":", alpha=0.55)

    # Diagonal axis-break marks
    d = 0.016
    kwargs = dict(transform=ax_lt.transAxes, color="black", clip_on=False, lw=1.4)
    ax_lt.plot((-d, +d), (-d * 2.5, +d * 2.5), **kwargs)
    ax_lt.plot((1 - d, 1 + d), (-d * 2.5, +d * 2.5), **kwargs)
    kwargs.update(transform=ax_lb.transAxes)
    ax_lb.plot((-d, +d), (1 - d * 0.7, 1 + d * 0.7), **kwargs)
    ax_lb.plot((1 - d, 1 + d), (1 - d * 0.7, 1 + d * 0.7), **kwargs)

    h_t, l_t = ax_lt.get_legend_handles_labels()
    h_b, l_b = ax_lb.get_legend_handles_labels()
    ax_lb.legend(
        h_t + h_b,
        l_t + l_b,
        loc="upper right",
        fontsize=10.5,
        framealpha=0.95,
        edgecolor="#bbbbbb",
    )

    ax_lb.set_xlabel("Temperature $T$ (K)")
    ax_lb.set_ylabel("Bandgap Energy $E_g$ (eV)")
    ax_lb.yaxis.set_label_coords(-0.14, 0.63)

    # --- RIGHT PANEL: 82 K-ANCHORED VARSHNI COLLAPSE + RESIDUALS ---
    T_uni = np.linspace(T_ANCHOR_K, 290.0, 300)
    dE_anchor_theo = (5.405e-4 * T_ANCHOR_K**2) / (T_ANCHOR_K + 204.0)
    dE_theo_meV = (
        dE_anchor_theo - (5.405e-4 * T_uni**2) / (T_uni + 204.0)
    ) * 1000.0
    ax_rt.plot(
        T_uni,
        dE_theo_meV,
        "--",
        color="black",
        lw=2.4,
        zorder=2,
        label="GaAs Ref. Varshni",
    )

    for r in plot_records:
        E_anchor = varshni_model(
            T_ANCHOR_K, r["E0_fit"], r["alpha_fit"], r["beta_fit"]
        )
        dE_meV = (r["E_gap"] - E_anchor) * 1000.0
        lbl = f"{r['label']} (RMSE = {r['RMSE_fit_meV']:.2f} meV)"
        ax_rt.plot(
            r["T_exp"],
            dE_meV,
            marker=r["marker"],
            linestyle="none",
            markersize=6.0,
            color=r["color"],
            alpha=0.9,
            label=lbl,
            zorder=3,
        )
        ax_rb.plot(
            r["T_exp"],
            r["residuals_meV"],
            marker=r["marker"],
            linestyle="none",
            markersize=5.2,
            color=r["color"],
            alpha=0.85,
            zorder=3,
        )

    ax_rt.set_xlim(72, 295)
    ax_rt.set_ylim(-84, 6)
    ax_rt.set_ylabel("$\\Delta E(T) = E_g(T) - E_g(82\\,\\mathrm{K})$ (meV)")
    ax_rt.grid(True, linestyle=":", alpha=0.55)
    ax_rt.legend(loc="lower left", fontsize=10.5, framealpha=0.95, edgecolor="#bbbbbb")
    plt.setp(ax_rt.get_xticklabels(), visible=False)

    ax_rb.axhline(0, color="black", linestyle="--", lw=1.4)
    ax_rb.axhspan(-0.5, 0.5, color="gray", alpha=0.14)
    max_res = max(
        1.5, max(np.max(np.abs(r["residuals_meV"])) for r in plot_records) * 1.15
    )
    ax_rb.set_ylim(-max_res, max_res)
    ax_rb.set_xlabel("Temperature $T$ (K)")
    ax_rb.set_ylabel("Residuals\n(meV)")
    ax_rb.grid(True, linestyle=":", alpha=0.55)

    fig.subplots_adjust(left=0.09, right=0.98, top=0.96, bottom=0.13)
    plt.show()


# ==============================================================================
# 5. RUN ANALYSIS ACROSS ALL PEAKS
# ==============================================================================

if __name__ == "__main__":
    SCRIPT_DIR = Path(__file__).parent.resolve()
    CSV_PATH = SCRIPT_DIR / "tracked_peaks.csv"

    # Set to False if you want to skip straight to the double-panel summary slide
    SHOW_INDIVIDUAL_PLOTS = True

    if not CSV_PATH.exists():
        print(f"Error: '{CSV_PATH}' not found. Run data_process.py first.")
    else:
        df_peaks = pd.read_csv(CSV_PATH)
        summary = []
        plot_records = []

        for peak_key, theo_cfg in THEORY_PARAMS.items():
            res = analyze_peak_varshni(
                df_peaks, peak_key, theo_cfg, show_plot=SHOW_INDIVIDUAL_PLOTS
            )
            if res:
                summary_row, plot_payload = res
                summary.append(summary_row)
                plot_records.append(plot_payload)

        if summary:
            df_sum = pd.DataFrame(summary)
            print("\n" + "=" * 70)
            print(" VARSHNI SUMMARY TABLE")
            print("=" * 70)
            print(df_sum.to_string(index=False))

            plot_varshni_presentation_slide(plot_records)