from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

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

HC = 1239.84193        # eV * nm
ALPHA_GAAS = 5.405e-4  # eV / K
BETA_GAAS = 204.0      # K
DELTA_LAMBDA = 0.5     # nm (spectrometer uncertainty from 532 nm check)
DELTA_T_SENSOR = 1.0   # K  (thermocouple precision)


def invert_varshni(E_meas, E0=1.5190, alpha=ALPHA_GAAS, beta=BETA_GAAS):
    """Analytically inverts E(T) = E0 - alpha * T^2 / (T + beta) for T >= 0."""
    dE = E0 - np.asarray(E_meas, dtype=float)
    T_out = np.full_like(dE, np.nan)
    valid = dE >= 0.0
    disc = dE[valid] ** 2 + 4.0 * alpha * beta * dE[valid]
    T_out[valid] = (dE[valid] + np.sqrt(disc)) / (2.0 * alpha)
    return T_out


def dE_dT_varshni(T, alpha=ALPHA_GAAS, beta=BETA_GAAS):
    return -alpha * (T**2 + 2.0 * beta * T) / ((T + beta) ** 2)


def check_temperature(df):
    bulk = df[
        (df["peak_name"] == "GaAs Bulk")
        & (df["amplitude_raw"] >= 85.0)
        & (df["center_err_nm"] <= 0.4)
    ].sort_values("temp_K").copy()

    T_nom = bulk["temp_K"].values
    has_edge = bulk["emg_band_edge_nm"].notna().values
    T_sensor = T_nom[has_edge]
    lam_edge = bulk["emg_band_edge_nm"].values[has_edge]
    E_edge = HC / lam_edge
    T_bulk = invert_varshni(E_edge, E0=1.5190)

    # Propagate optical (Delta lambda + EMG fit) and sensor (Delta T) uncertainties
    d_lam = np.sqrt(DELTA_LAMBDA**2 + bulk["center_err_nm"].values[has_edge] ** 2)
    sigma_E = (HC / (lam_edge**2)) * d_lam
    sigma_T_bulk = sigma_E / np.abs(dE_dT_varshni(T_sensor))
    sigma_T_tot = np.sqrt(sigma_T_bulk**2 + DELTA_T_SENSOR**2)

    diff_bulk = T_bulk - T_sensor

    print("=" * 72)
    print(f" TEMPERATURE CALIBRATION CHECK — GaAs Bulk ({len(T_sensor)} spectra)")
    print("=" * 72)
    print(
        f"Mean (T_bulk - T_sensor)     = {np.nanmean(diff_bulk):+.2f} ± {np.nanstd(diff_bulk):.2f} K"
    )
    print(
        f"Min / Max deviation          = {np.nanmin(diff_bulk):+.2f} K / {np.nanmax(diff_bulk):+.2f} K"
    )
    print(
        f"Median 1σ combined error     = ±{np.median(sigma_T_tot):.2f} K"
    )

    fig, ax = plt.subplots(figsize=(9.5, 5.6))

    ax.axhline(
        0,
        color="black",
        linestyle="--",
        lw=1.6,
        zorder=2,
        label=r"Ideal match ($T_{\mathrm{bulk}} = T_{\mathrm{sensor}}$)",
    )
    ax.errorbar(
        T_sensor,
        diff_bulk,
        yerr=sigma_T_tot,
        fmt="o-",
        markersize=6,
        color="#1f77b4",
        ecolor="#1f77b4",
        elinewidth=1.4,
        capsize=3,
        zorder=3,
        label=r"$T_{\mathrm{bulk}} - T_{\mathrm{sensor}}$ ($\pm 1\sigma$: $\Delta\lambda,\,\sigma_{\mathrm{fit}},\,\Delta T_{\mathrm{sensor}}$)",
    )

    ax.set_xlabel(r"Recorded Sensor Temperature $T_{\mathrm{sensor}}$ (K)")
    ax.set_ylabel(r"$T_{\mathrm{bulk}} - T_{\mathrm{sensor}}$ (K)")

    y_lo = min(-3.5, float(np.nanmin(diff_bulk - sigma_T_tot)) - 1.5)
    y_hi = max(9.5, float(np.nanmax(diff_bulk + sigma_T_tot)) + 3.5)
    ax.set_ylim(y_lo, y_hi)

    ax.grid(True, linestyle=":", alpha=0.55)
    ax.legend(loc="upper right", framealpha=0.95, edgecolor="#bbbbbb")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    SCRIPT_DIR = Path(__file__).parent.resolve()
    df = pd.read_csv(SCRIPT_DIR / "tracked_peaks.csv")
    check_temperature(df)