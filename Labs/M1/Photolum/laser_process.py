from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from data_process import (
    get_global_detector_baseline,
    get_global_detector_noise,
    load_spectrum_file,
    parse_filename,
)

plt.rcParams.update({
    "figure.figsize": (8.5, 5.2),
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "font.size": 14,          # Base size (affects text boxes / annotations)
    "axes.titlesize": 20,     # Plot title
    "axes.titleweight": "bold",
    "axes.labelsize": 16,     # X and Y axis titles
    "xtick.labelsize": 14,    # X axis numbers
    "ytick.labelsize": 14,    # Y axis numbers
    "legend.fontsize": 13,    # Legend text
    "lines.linewidth": 2.5,   # Thicker plot lines
    "lines.markersize": 6.5,  # Larger data points
    "axes.linewidth": 1.3,    # Slightly bolder axis box
})

SCRIPT_DIR = Path(__file__).parent.resolve()
DATA_DIR = SCRIPT_DIR / "Data"

temps_k, centroids, fwhms, pixel_steps = [], [], [], []

for fpath in sorted(DATA_DIR.glob("s_*_*.txt")):
    meta = parse_filename(fpath.name)
    if not meta:
        continue
    wl, raw = load_spectrum_file(fpath)
    floor = get_global_detector_baseline(wl, raw)
    noise = get_global_detector_noise(wl, raw)

    # Isolate 528.5 - 535.5 nm filter/laser leakage band
    mask = (wl >= 528.5) & (wl <= 535.5)
    x = wl[mask]
    y = np.maximum(0.0, raw[mask] - floor)

    if len(x) > 2:
        pixel_steps.append(float(np.median(np.diff(x))))

    if np.sum(y) > 50 and np.max(y) > 5.0 * noise:
        centroid = float(np.sum(x * y) / np.sum(y))
        temps_k.append(meta["temp_K"])
        centroids.append(centroid)

        # Measure 532 nm laser FWHM (~spectrometer optical resolution)
        peak_idx = int(np.argmax(y))
        half_max = 0.5 * y[peak_idx]
        left_below = np.where(y[:peak_idx] < half_max)[0]
        right_below = np.where(y[peak_idx + 1 :] < half_max)[0]
        if len(left_below) > 0 and len(right_below) > 0:
            iL = int(left_below[-1])
            xL = float(np.interp(half_max, [y[iL], y[iL + 1]], [x[iL], x[iL + 1]]))
            iR = int(peak_idx + 1 + right_below[0])
            xR = float(np.interp(half_max, [y[iR], y[iR - 1]], [x[iR], x[iR - 1]]))
            fwhms.append(xR - xL)

temps_k = np.array(temps_k)
centroids = np.array(centroids)
fwhms = np.array(fwhms)

# Sort by temperature ascending
order = np.argsort(temps_k)
temps_k, centroids = temps_k[order], centroids[order]

px_step = float(np.mean(pixel_steps)) if pixel_steps else np.nan
mean_c = float(np.mean(centroids))

print(f"Spectra analyzed        = {len(temps_k)}")
print(f"Pixel spacing @ 532 nm  = {px_step:.3f} nm/pixel")
if len(fwhms) > 0:
    print(f"532 nm Laser FWHM       = {np.mean(fwhms):.3f} ± {np.std(fwhms):.3f} nm (spectrometer resolution)")
print(f"532 nm Centroid Mean    = {mean_c:.3f} ± {np.std(centroids):.3f} nm (offset vs 532.0: {mean_c - 532.0:+.3f} nm)")
print(f"Total Drift (max - min) = {np.ptp(centroids):.3f} nm ({np.ptp(centroids) / px_step:.2f} pixels)")

plt.figure(figsize=(8.5, 4.8))
plt.axhspan(531.5, 532.5, color="gray", alpha=0.14, label="$\\pm 0.5$ nm ($\\Delta\\lambda$ bound)")
plt.plot(temps_k, centroids, "o-", color="forestgreen")
plt.axhline(532.0, color="gray", linestyle="--", label="Nominal = 532.0 nm")
plt.axhline(mean_c, color="red", linestyle=":", label=f"Mean = {mean_c:.3f} nm")
plt.xlabel("Temperature $T$ (K)")
plt.ylabel("Wavelength (nm)")
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend(loc="best", framealpha=0.92)
plt.tight_layout()
plt.show()