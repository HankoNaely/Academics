import re
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.transforms import Bbox
import numpy as np
import pandas as pd
from scipy.ndimage import median_filter
from scipy.optimize import curve_fit
from scipy.special import erfc, erfcx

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
    "legend.fontsize": 12,
    "lines.linewidth": 2.5,
    "lines.markersize": 6.5,
    "axes.linewidth": 1.3,
})

# ==============================================================================
# 1. PHYSICAL PARAMETERS
# ==============================================================================

HC = 1239.84193        # eV * nm
KB_EV = 8.617333e-5    # eV / K

# Varshni coefficients for GaAs and its alloys
T0_K = 82.15
VARSHNI_ALPHA = 5.405e-4  # eV/K
VARSHNI_BETA = 204.0      # K

BANDS_CONFIG = {
    "AlGaAs_Barrier": {
        "roi": (638.0, 682.0),
        "components": [
            {"name": "AlGaAs (652nm Shoulder)", "center_nm": 649.5, "model": "pv"},
            {"name": "AlGaAs Barrier (Main)", "center_nm": 664.5, "model": "pv"},
        ],
    },
    "GaAs_InGaAs_Region": {
        "roi": (730.0, 860.0),
        "components": [
            {"name": "GaAs 5nm QW", "center_nm": 767.6, "model": "pv"},
            {"name": "GaAs 8nm (Shoulder)", "center_nm": 786.1, "model": "pv"},
            {"name": "GaAs 8nm (Main)", "center_nm": 793.3, "model": "pv"},
            {"name": "GaAs Bulk", "center_nm": 821.7, "model": "emg"},
            {"name": "InGaAs (Shoulder)", "center_nm": 832.2, "model": "pv"},
            {"name": "InGaAs 8nm (Main)", "center_nm": 839.0, "model": "pv"},
        ],
    },
}


# ==============================================================================
# 2. FILE PARSER & LOADER
# ==============================================================================


def parse_filename(filename):
    """Extracts index, temperature (°C, K), and integration time from filename."""
    stem = Path(filename).stem
    pattern = r"s_(\d+)_([pm])(\d+)_(\d+)"
    match = re.match(pattern, stem)
    if not match:
        return None

    idx, sign, temp_val, int_time = match.groups()
    temp_c = float(temp_val) if sign == "p" else -float(temp_val)
    temp_k = temp_c + 273.15

    return {
        "s_index": int(idx),
        "temp_C": temp_c,
        "temp_K": temp_k,
        "int_time_ms": float(int_time),
    }


def load_spectrum_file(filepath):
    """Loads SpectraSuite text data, handling headers and comma decimals."""
    wavelengths = []
    intensities = []
    reading_data = False

    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if ">>>>>Begin Processed Spectral Data<<<<<" in line:
                reading_data = True
                continue
            if ">>>>>End Processed Spectral Data<<<<<" in line:
                break
            if reading_data and line:
                parts = line.split()
                if len(parts) >= 2:
                    wl = float(parts[0].replace(",", "."))
                    val = float(parts[1].replace(",", "."))
                    wavelengths.append(wl)
                    intensities.append(val)

    return np.array(wavelengths), np.array(intensities)


# ==============================================================================
# 3. PHYSICS HELPERS, BASELINE, PSEUDO-VOIGT & LEFT-TAILED EMG
# ==============================================================================


def varshni_predict_wavelength(lambda_t0, temp_k):
    """Predicts the redshifted wavelength at temp_k given its position at T0_K."""
    e_t0 = HC / lambda_t0
    shift_t0 = (VARSHNI_ALPHA * T0_K**2) / (T0_K + VARSHNI_BETA)
    shift_tk = (VARSHNI_ALPHA * temp_k**2) / (temp_k + VARSHNI_BETA)
    e_tk = e_t0 - (shift_tk - shift_t0)
    return HC / e_tk


def get_global_detector_baseline(wavelengths, intensities):
    """Measures dark/electronic floor in peak-free 925 - 975 nm window (float)."""
    mask = (wavelengths >= 925.0) & (wavelengths <= 975.0)
    return float(np.median(intensities[mask]))


def get_global_detector_noise(wavelengths, intensities):
    """Robust MAD-based noise std in peak-free 925 - 975 nm window."""
    mask = (wavelengths >= 925.0) & (wavelengths <= 975.0)
    vals = intensities[mask]
    med = np.median(vals)
    mad = float(np.median(np.abs(vals - med))) * 1.4826
    return max(mad, 1.0)


def asym_pseudo_voigt(x, a, mu, sigma_l, sigma_r, eta):
    """Asymmetric Pseudo-Voigt profile with sigma_l >= sigma_r."""
    sigma = np.where(x < mu, sigma_l, sigma_r)
    gamma = sigma * np.sqrt(2.0 * np.log(2.0))

    gauss = np.exp(-((x - mu) ** 2) / (2.0 * sigma**2))
    lorentz = 1.0 / (1.0 + ((x - mu) / gamma) ** 2)
    return a * (eta * lorentz + (1.0 - eta) * gauss)


def pseudo_voigt_area(a, sigma_l, sigma_r, eta):
    """Exact analytical integral of the asymmetric Pseudo-Voigt peak."""
    gauss_factor = np.sqrt(2.0 * np.pi)
    lorentz_factor = np.pi * np.sqrt(2.0 * np.log(2.0))
    return (
        a
        * 0.5
        * (sigma_l + sigma_r)
        * ((1.0 - eta) * gauss_factor + eta * lorentz_factor)
    )


def _emg_left_pdf(delta, sigma, tau):
    """Unit-area left-tailed EMG PDF evaluated at delta = x - mu0.
    Uses erfcx for z >= 0 to guarantee zero overflow/NaN.
    """
    z = (sigma / tau + delta / sigma) / np.sqrt(2.0)
    neg = z < 0.0
    out = np.empty_like(z, dtype=float)
    if np.any(neg):
        out[neg] = (
            0.5
            / tau
            * np.exp(0.5 * (sigma / tau) ** 2 + delta[neg] / tau)
            * erfc(z[neg])
        )
    pos = ~neg
    if np.any(pos):
        out[pos] = (
            0.5
            / tau
            * np.exp(-0.5 * (delta[pos] / sigma) ** 2)
            * erfcx(z[pos])
        )
    return out


def _emg_left_pdf_scalar(delta, sigma, tau):
    """Scalar version of _emg_left_pdf for fast root-finding of peak mode."""
    z = (sigma / tau + delta / sigma) / np.sqrt(2.0)
    if z < 0.0:
        return 0.5 / tau * np.exp(0.5 * (sigma / tau) ** 2 + delta / tau) * float(erfc(z))
    return 0.5 / tau * np.exp(-0.5 * (delta / sigma) ** 2) * float(erfcx(z))


def emg_left_mode_and_peak(mu0, sigma, tau):
    """Finds exact mode (delta_star < 0) and unit-area peak height f_max
    using f'(delta) = 0 <=> f_pdf(delta) = gauss_pdf(delta).
    """
    inv_sqrt2pi_sig = 1.0 / (np.sqrt(2.0 * np.pi) * sigma)
    lo = -5.0 * sigma
    hi = 0.0

    for _ in range(10):
        f_lo = _emg_left_pdf_scalar(lo, sigma, tau)
        g_lo = inv_sqrt2pi_sig * np.exp(-0.5 * (lo / sigma) ** 2)
        if f_lo > g_lo:
            break
        lo *= 2.0

    for _ in range(28):
        mid = 0.5 * (lo + hi)
        f_mid = _emg_left_pdf_scalar(mid, sigma, tau)
        g_mid = inv_sqrt2pi_sig * np.exp(-0.5 * (mid / sigma) ** 2)
        if f_mid > g_mid:
            lo = mid
        else:
            hi = mid

    delta_star = 0.5 * (lo + hi)
    f_max = inv_sqrt2pi_sig * np.exp(-0.5 * (delta_star / sigma) ** 2)
    return mu0 + delta_star, float(f_max)


def emg_left(x, a, mu0, sigma, tau):
    """Left-tailed EMG normalized so `a` is the exact peak height at the mode."""
    _, f_max = emg_left_mode_and_peak(mu0, sigma, tau)
    return (a / f_max) * _emg_left_pdf(x - mu0, sigma, tau)


def emg_left_fwhm_and_area(a, sigma, tau):
    """Returns FWHM (nm) and exact analytical area for emg_left."""
    mu_peak, f_max = emg_left_mode_and_peak(0.0, sigma, tau)
    area = a / f_max

    x_grid = np.linspace(mu_peak - 5.0 * tau - 4.0 * sigma, 4.0 * sigma, 600)
    y_norm = _emg_left_pdf(x_grid, sigma, tau) / f_max
    above = np.where(y_norm >= 0.5)[0]
    fwhm = (
        float(x_grid[above[-1]] - x_grid[above[0]])
        if len(above) >= 2
        else float(2.35482 * sigma + tau * np.log(2.0))
    )
    return fwhm, float(area)


def make_band_model(models):
    """Builds a vectorized band model for a mixed list of 'pv' and 'emg' peaks."""

    def _model(x, *params):
        x_mid = 0.5 * (x[0] + x[-1])
        y = params[0] + params[1] * (x - x_mid)
        idx = 2
        for m in models:
            if m == "emg":
                a, mu0, sig, tau = params[idx : idx + 4]
                y += emg_left(x, a, mu0, sig, tau)
                idx += 4
            else:
                a, mu, sig_r, d_sig_l, eta = params[idx : idx + 5]
                y += asym_pseudo_voigt(x, a, mu, sig_r + d_sig_l, sig_r, eta)
                idx += 5
        return y

    return _model


# ==============================================================================
# 4. SIMPLIFIED CONSTRAINED MULTI-PEAK FITTER
# ==============================================================================


def fit_single_band(x_full, y_full, roi, components, global_baseline, temp_k):
    """Fits one continuous spectral band and returns (x, y, popt, pcov, bounds, model_fn)."""
    mask = (x_full >= roi[0]) & (x_full <= roi[1])
    x = x_full[mask]
    y = y_full[mask]

    if len(x) < 10:
        return None, None, None, None, None, None

    b0_min = max(0.0, global_baseline - 25.0)
    b0_max = max(b0_min + 1.0, global_baseline + 25.0)
    b0_init = float(np.clip(global_baseline, b0_min + 1e-3, b0_max - 1e-3))

    p0 = [b0_init, 0.0]
    bounds_min = [b0_min, -0.30]
    bounds_max = [b0_max, 0.30]

    local_signal = max(10.0, float(np.max(y)) - global_baseline)
    amp_max = max(100.0, float(np.max(y)) * 2.5 + 50.0)

    models = [c.get("model", "pv") for c in components]
    model_fn = make_band_model(models)

    for comp in components:
        mu_g = comp["center_nm"]
        a_g = float(np.clip(comp.get("a0", 0.3 * local_signal), 1e-3, amp_max - 1e-3))
        sig_g = float(comp.get("sig0", 2.0))
        mtype = comp.get("model", "pv")

        if mtype == "emg":
            # Expected kT Boltzmann tail in nm: lambda^2 * kB * T / hc
            tau_thermal = (mu_g**2 / HC) * KB_EV * temp_k
            tau_max = max(10.0, 2.5 * tau_thermal)
            tau_g = float(np.clip(tau_thermal, 1.2, tau_max - 0.2))
            sig_g = float(np.clip(sig_g, 0.85, 5.9))
            mu0_g = mu_g + min(2.0, 0.3 * tau_g)

            p0.extend([a_g, mu0_g, sig_g, tau_g])
            bounds_min.extend([0.0, mu_g - 2.5, 0.80, 1.0])
            bounds_max.extend([amp_max, mu_g + 6.5, 6.0, tau_max])
        else:
            is_shoulder = "Shoulder" in comp["name"]
            sig_r_max = 4.5 if is_shoulder else 6.0
            d_sig_l_max = 2.5 if is_shoulder else 5.0

            sig_r_g = float(np.clip(sig_g, 0.85, sig_r_max - 0.1))
            p0.extend([a_g, mu_g, sig_r_g, 0.5, 0.2])
            bounds_min.extend([0.0, mu_g - 2.5, 0.80, 0.0, 0.0])
            bounds_max.extend([amp_max, mu_g + 2.5, sig_r_max, d_sig_l_max, 0.55])

    try:
        popt, pcov = curve_fit(
            model_fn,
            x,
            y,
            p0=p0,
            bounds=(bounds_min, bounds_max),
            maxfev=50000,
        )
        return x, y, popt, pcov, (bounds_min, bounds_max), model_fn
    except Exception as e:
        print(f"[Fit Failed] T={temp_k:.2f} K, ROI=({roi[0]:.1f}, {roi[1]:.1f}): {e}")
        return x, y, None, None, (bounds_min, bounds_max), model_fn


# ==============================================================================
# 5. VISUAL INSPECTION (FULL SPECTRUM PLOT)
# ==============================================================================


def _rects_overlap(b1, b2, pad=8.0):
    return not (
        b1.x1 + pad < b2.x0
        or b1.x0 - pad > b2.x1
        or b1.y1 + pad < b2.y0
        or b1.y0 - pad > b2.y1
    )


def _rect_hits_points(bbox, pts_pix, pad=8.0):
    if len(pts_pix) == 0:
        return 0
    hits = (
        (pts_pix[:, 0] >= bbox.x0 - pad)
        & (pts_pix[:, 0] <= bbox.x1 + pad)
        & (pts_pix[:, 1] >= bbox.y0 - pad)
        & (pts_pix[:, 1] <= bbox.y1 + pad)
    )
    return int(np.sum(hits))


def plot_spectrum_inspection(s_target, data_folder="Data"):
    """Loads spectrum s_{s_target} and displays the diagnostic decomposition plot."""
    folder = Path(data_folder)
    matches = list(folder.glob(f"s_{s_target}_*.txt"))
    if not matches:
        print(f"Error: Could not find file for s_{s_target} in '{folder}'.")
        return

    filepath = matches[0]
    meta = parse_filename(filepath.name)
    wl, raw_int = load_spectrum_file(filepath)
    temp_k = meta["temp_K"]

    global_bl = get_global_detector_baseline(wl, raw_int)

    x_min_plot = varshni_predict_wavelength(635.0, temp_k)
    x_max_plot = varshni_predict_wavelength(865.0, temp_k)

    fig, ax = plt.subplots(figsize=(14, 7.5))

    display_mask = (wl >= x_min_plot - 5) & (wl <= x_max_plot + 5)
    ax.scatter(
        wl[display_mask],
        raw_int[display_mask],
        color="black",
        s=12,
        alpha=0.45,
        label="Experimental Data",
        zorder=2,
    )
    ax.axhline(
        global_bl,
        color="gray",
        linestyle="--",
        lw=1.5,
        label=f"Detector Floor ({global_bl:.1f} cts)",
        zorder=1,
    )

    colors = [
        "#0072B2",  # AlGaAs (652nm Shoulder)
        "#009E73",  # AlGaAs Barrier (Main)
        "#D95F02",  # GaAs 5nm QW
        "#6A3D9A",  # GaAs 8nm (Shoulder)
        "#0072B2",  # GaAs 8nm (Main)
        "#009E73",  # GaAs Bulk
        "#C51B8A",  # InGaAs (Shoulder)
        "#D95F02",  # InGaAs 8nm (Main)
    ]
    color_idx = 0
    pending_annotations = []
    fit_x_all, fit_y_all = [], []

    for _, config in BANDS_CONFIG.items():
        roi_min = varshni_predict_wavelength(config["roi"][0], temp_k)
        roi_max = varshni_predict_wavelength(config["roi"][1], temp_k)
        shifted_roi = (roi_min, roi_max)

        comps_shifted = [
            {
                "name": c["name"],
                "center_nm": varshni_predict_wavelength(c["center_nm"], temp_k),
                "model": c.get("model", "pv"),
            }
            for c in config["components"]
        ]

        x_b, _, popt, _, _, model_fn = fit_single_band(
            wl, raw_int, shifted_roi, comps_shifted, global_bl, temp_k
        )

        if popt is None:
            continue

        x_fine = np.linspace(x_b[0], x_b[-1], 600)
        x_mid = 0.5 * (x_b[0] + x_b[-1])
        y_bl_fine = popt[0] + popt[1] * (x_fine - x_mid)
        y_total_fine = model_fn(x_fine, *popt)

        fit_x_all.append(x_fine)
        fit_y_all.append(y_total_fine)

        ax.plot(
            x_fine,
            y_total_fine,
            color="red",
            lw=2.2,
            zorder=4,
            label="Total Fit" if color_idx == 0 else "",
        )

        idx = 2
        for c in comps_shifted:
            mtype = c.get("model", "pv")
            if mtype == "emg":
                a, mu0, sig, tau = popt[idx : idx + 4]
                idx += 4
                mu_peak, _ = emg_left_mode_and_peak(mu0, sig, tau)
                y_comp = emg_left(x_fine, a, mu0, sig, tau)
            else:
                a, mu_peak, sig_r, d_sig_l, eta = popt[idx : idx + 5]
                idx += 5
                sig_l = sig_r + d_sig_l
                y_comp = asym_pseudo_voigt(x_fine, a, mu_peak, sig_l, sig_r, eta)

            energy = HC / mu_peak
            y_peak = y_bl_fine + y_comp
            col = colors[color_idx % len(colors)]
            color_idx += 1

            ax.plot(x_fine, y_peak, linestyle=":", color=col, lw=2.0, zorder=3)
            ax.fill_between(x_fine, y_bl_fine, y_peak, color=col, alpha=0.24)

            if a > 35.0:
                bl_at_mu = popt[0] + popt[1] * (mu_peak - x_mid)
                pending_annotations.append(
                    {
                        "text": f"{c['name']}\n{mu_peak:.1f} nm ({energy:.3f} eV)",
                        "xy": (mu_peak, bl_at_mu + a),
                        "color": col,
                    }
                )

    ylim_bot = max(0.0, global_bl - 80.0)
    ylim_top = float(np.max(raw_int[display_mask])) * 1.38
    ax.set_title(
        f"Spectrum s_{meta['s_index']} — Temp: {meta['temp_C']} °C ({temp_k:.1f} K) — Tint: {meta['int_time_ms']:.0f} ms",
        fontsize=13,
        fontweight="bold",
    )
    ax.set_xlabel("Wavelength (nm)")
    ax.set_ylabel("Raw Intensity (counts)")
    ax.set_xlim(x_min_plot, x_max_plot)
    ax.set_ylim(ylim_bot, ylim_top)
    ax.grid(True, linestyle="--", alpha=0.4)
    leg = ax.legend(loc="upper left", framealpha=0.9)

    ann_objs = []
    for item in pending_annotations:
        ann = ax.annotate(
            item["text"],
            xy=item["xy"],
            xytext=item["xy"],
            ha="center",
            va="bottom",
            arrowprops=dict(arrowstyle="->", color=item["color"], lw=1.4),
            fontsize=10.5,
            fontweight="bold",
            zorder=6,
            bbox=dict(
                boxstyle="round,pad=0.3",
                facecolor="white",
                edgecolor=item["color"],
                alpha=0.92,
            ),
        )
        ann_objs.append((ann, item))

    fig.tight_layout()
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    ax_bbox = ax.get_window_extent(renderer)
    leg_bbox = leg.get_window_extent(renderer)

    y_smooth = median_filter(raw_int[display_mask], size=3)
    obs_x = np.concatenate([wl[display_mask]] + fit_x_all)
    obs_y = np.concatenate([y_smooth] + fit_y_all)
    obs_pts_pix = ax.transData.transform(np.column_stack([obs_x, obs_y]))

    y_span = ylim_top - ylim_bot
    dx_candidates = [0.0, -8.0, 8.0, -16.0, 16.0, -25.0, 25.0, -35.0, 35.0]
    dy_candidates = [0.04, 0.10, 0.17, 0.24, 0.32, 0.40, 0.49]

    order = sorted(range(len(ann_objs)), key=lambda i: ann_objs[i][1]["xy"][1], reverse=True)
    placed_boxes = []

    for i in order:
        ann, item = ann_objs[i]
        px, py = item["xy"]
        cur_bbox = ann.get_window_extent(renderer)
        w, h = cur_bbox.width, cur_bbox.height

        best_score = np.inf
        best_pos = (px, py + 0.05 * y_span)
        best_box = cur_bbox

        for dy_f in dy_candidates:
            for dx in dx_candidates:
                tx = float(np.clip(px + dx, x_min_plot + 4.0, x_max_plot - 4.0))
                ty = py + dy_f * y_span
                cx, by = ax.transData.transform((tx, ty))
                cand = Bbox.from_bounds(cx - 0.5 * w, by, w, h)

                inside = (
                    cand.x0 >= ax_bbox.x0 + 6
                    and cand.x1 <= ax_bbox.x1 - 6
                    and cand.y0 >= ax_bbox.y0 + 6
                    and cand.y1 <= ax_bbox.y1 - 6
                )
                if not inside:
                    continue

                leg_hit = 1 if _rects_overlap(cand, leg_bbox, pad=10.0) else 0
                box_hits = sum(_rects_overlap(cand, pb, pad=8.0) for pb in placed_boxes)
                pt_hits = _rect_hits_points(cand, obs_pts_pix, pad=8.0)

                dist_pen = (dx / 14.0) ** 2 + (dy_f / 0.12) ** 2
                score = leg_hit * 1e6 + box_hits * 1e4 + pt_hits * 200.0 + dist_pen

                if score < best_score:
                    best_score = score
                    best_pos = (tx, ty)
                    best_box = cand
                    if leg_hit == 0 and box_hits == 0 and pt_hits == 0:
                        break
            if best_score < 200.0:
                break

        ann.set_position(best_pos)
        placed_boxes.append(best_box)

    plt.show()


# ==============================================================================
# 6. FULL DATASET TRACKER (ACROSS ALL TEMPERATURES)
# ==============================================================================


def analyze_all_spectra(data_folder="Data", output_csv="tracked_peaks.csv"):
    """Processes all files from lowest T to highest T and exports tracked_peaks.csv."""
    folder = Path(data_folder)
    file_list = sorted(folder.glob("s_*_*.txt"))

    parsed_files = []
    for f in file_list:
        meta = parse_filename(f.name)
        if meta:
            meta["path"] = f
            parsed_files.append(meta)

    parsed_files = sorted(parsed_files, key=lambda k: k["temp_K"])
    if not parsed_files:
        print(f"Error: No matching spectrum files found in '{folder}'.")
        return pd.DataFrame()

    all_results = []
    print(
        f"Processing {len(parsed_files)} files from {parsed_files[0]['temp_K']:.1f} K to {parsed_files[-1]['temp_K']:.1f} K..."
    )

    prev_state = {
        band_name: [{"a0": None, "sig0": 2.0} for _ in config["components"]]
        for band_name, config in BANDS_CONFIG.items()
    }

    for file_info in parsed_files:
        wl, raw_int = load_spectrum_file(file_info["path"])
        tint = file_info["int_time_ms"]
        temp_k = file_info["temp_K"]
        global_bl = get_global_detector_baseline(wl, raw_int)
        noise_std = get_global_detector_noise(wl, raw_int)

        for band_name, config in BANDS_CONFIG.items():
            roi_min = varshni_predict_wavelength(config["roi"][0], temp_k)
            roi_max = varshni_predict_wavelength(config["roi"][1], temp_k)
            shifted_roi = (roi_min, roi_max)

            comps_for_fit = []
            for i, c in enumerate(config["components"]):
                comp_dict = {
                    "name": c["name"],
                    "center_nm": varshni_predict_wavelength(c["center_nm"], temp_k),
                    "model": c.get("model", "pv"),
                    "sig0": prev_state[band_name][i]["sig0"],
                }
                if prev_state[band_name][i]["a0"] is not None:
                    comp_dict["a0"] = prev_state[band_name][i]["a0"]
                comps_for_fit.append(comp_dict)

            x, y, popt, pcov, bounds, model_fn = fit_single_band(
                wl, raw_int, shifted_roi, comps_for_fit, global_bl, temp_k
            )

            if popt is None:
                print(
                    f"[Skipped] s_{file_info['s_index']} ({temp_k:.1f} K) band '{band_name}'"
                )
                continue

            bmin, bmax = bounds
            y_fit = model_fn(x, *popt)
            band_rmse = float(np.sqrt(np.mean((y - y_fit) ** 2)))
            band_snr = (float(np.max(y)) - global_bl) / noise_std

            with np.errstate(invalid="ignore"):
                perr = np.sqrt(np.diag(pcov))

            bl_hit = (
                abs(popt[0] - bmin[0]) < 1e-3
                or abs(popt[0] - bmax[0]) < 1e-3
                or abs(popt[1] - bmin[1]) < 1e-4
                or abs(popt[1] - bmax[1]) < 1e-4
            )

            idx = 2
            for i, c in enumerate(config["components"]):
                mtype = c.get("model", "pv")

                if mtype == "emg":
                    a_fit = float(popt[idx])
                    mu0_fit = float(popt[idx + 1])
                    sig_fit = float(popt[idx + 2])
                    tau_fit = float(popt[idx + 3])

                    mu_err = float(perr[idx + 1])
                    if not np.isfinite(mu_err):
                        mu_err = 5.0

                    peak_hit_bound = (
                        bl_hit
                        or abs(mu0_fit - bmin[idx + 1]) < 1e-3
                        or abs(mu0_fit - bmax[idx + 1]) < 1e-3
                        or abs(sig_fit - bmax[idx + 2]) < 1e-3
                        or abs(tau_fit - bmin[idx + 3]) < 1e-3
                        or abs(tau_fit - bmax[idx + 3]) < 1e-3
                    )
                    idx += 4

                    mu_peak, _ = emg_left_mode_and_peak(mu0_fit, sig_fit, tau_fit)
                    fwhm_nm, area_raw = emg_left_fwhm_and_area(a_fit, sig_fit, tau_fit)
                    sig_l_val = np.nan
                    sig_r_val = sig_fit
                    eta_val = np.nan
                    emg_band_edge_nm = mu0_fit
                    emg_tau_nm = tau_fit
                    emg_tau_mev = HC * tau_fit / (mu_peak**2) * 1000.0

                    if band_snr > 5.0 and a_fit > 25.0 and mu_err < 1.0:
                        prev_state[band_name][i]["a0"] = a_fit
                        prev_state[band_name][i]["sig0"] = sig_fit
                else:
                    a_fit = float(popt[idx])
                    mu_peak = float(popt[idx + 1])
                    sig_r_fit = float(popt[idx + 2])
                    d_sig_l_fit = float(popt[idx + 3])
                    sig_l_fit = sig_r_fit + d_sig_l_fit
                    eta_fit = float(popt[idx + 4])

                    mu_err = float(perr[idx + 1])
                    if not np.isfinite(mu_err):
                        mu_err = 5.0

                    peak_hit_bound = (
                        bl_hit
                        or abs(mu_peak - bmin[idx + 1]) < 1e-3
                        or abs(mu_peak - bmax[idx + 1]) < 1e-3
                        or abs(sig_r_fit - bmax[idx + 2]) < 1e-3
                        or abs(d_sig_l_fit - bmax[idx + 3]) < 1e-3
                        or abs(eta_fit - bmax[idx + 4]) < 1e-3
                    )
                    idx += 5

                    fwhm_nm = 1.17741 * (sig_l_fit + sig_r_fit)
                    area_raw = pseudo_voigt_area(a_fit, sig_l_fit, sig_r_fit, eta_fit)
                    sig_l_val = sig_l_fit
                    sig_r_val = sig_r_fit
                    eta_val = eta_fit
                    emg_band_edge_nm = np.nan
                    emg_tau_nm = np.nan
                    emg_tau_mev = np.nan

                    if band_snr > 5.0 and a_fit > 25.0 and mu_err < 1.0:
                        prev_state[band_name][i]["a0"] = a_fit
                        prev_state[band_name][i]["sig0"] = 0.5 * (sig_l_fit + sig_r_fit)

                all_results.append(
                    {
                        "s_index": file_info["s_index"],
                        "temp_K": temp_k,
                        "temp_C": file_info["temp_C"],
                        "band": band_name,
                        "peak_name": c["name"],
                        "model": mtype,
                        "center_nm": mu_peak,
                        "center_err_nm": mu_err,
                        "energy_eV": HC / mu_peak,
                        "fwhm_nm": fwhm_nm,
                        "sig_l_nm": sig_l_val,
                        "sig_r_nm": sig_r_val,
                        "eta_lorentz": eta_val,
                        "emg_band_edge_nm": emg_band_edge_nm,
                        "emg_tau_nm": emg_tau_nm,
                        "emg_tau_meV": emg_tau_mev,
                        "amplitude_raw": a_fit,
                        "amplitude_norm": a_fit / tint,
                        "area_norm": area_raw / tint,
                        "baseline_raw": float(popt[0]),
                        "baseline_slope": float(popt[1]),
                        "band_rmse_cts": band_rmse,
                        "hit_bound": peak_hit_bound,
                    }
                )

    df = pd.DataFrame(all_results)
    df.to_csv(output_csv, index=False)
    print(f"Done! Results saved to '{output_csv}'.")
    return df


# ==============================================================================
# MAIN ENTRY POINT
# ==============================================================================

if __name__ == "__main__":
    SCRIPT_DIR = Path(__file__).parent.resolve()
    DATA_DIR = SCRIPT_DIR / "Data"

    # Batch process all spectra -> generates tracked_peaks.csv
    df_results = analyze_all_spectra(
        data_folder=DATA_DIR, output_csv=SCRIPT_DIR / "tracked_peaks.csv"
    )

    # Visually inspect s_20 and s_40
    plot_spectrum_inspection(s_target=20, data_folder=DATA_DIR)
    plot_spectrum_inspection(s_target=40, data_folder=DATA_DIR)