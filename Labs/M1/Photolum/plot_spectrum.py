import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks, savgol_filter


# SETTINGS
FILEPATH = '/home/hanko/Documents/Academics/Labs/M1/Photolum/spectre_1_td.txt'
T_MEAS = 83.0            # K
LASER_NM = 532.0         
MIN_PROMINENCE = 100      # counts sensitivity to make it a peak


# THEORETICAL LINES
alpha, beta = 5.4e-4, 204.0
hc = 1239.84193                      # eV.nm
x_In, x_Al = 0.043, 0.32

Eg_GaAs_0K = 1.519
Eg_InGaAs_0K = 1.519 - 1.087 * x_In - 0.460 * x_In * (1 - x_In)
Eg_AlGaAs_0K = 1.519 + 1.155 * x_Al + 0.37 * x_Al**2

# confinement energies (eV): Ec_e + Ec_h
conf = {
    'GaAs 5 nm QW':      (78.3 + 14.7) * 1e-3,
    'GaAs 8 nm QW':      (42.9 + 6.85) * 1e-3,
    'GaAs bulk':         0.0,
    'InGaAs 8 nm QW':    (19.8 + 5.01) * 1e-3,
}
gap0 = {
    'GaAs 5 nm QW': Eg_GaAs_0K,
    'GaAs 8 nm QW': Eg_GaAs_0K,
    'GaAs bulk': Eg_GaAs_0K,
    'InGaAs 8 nm QW': Eg_InGaAs_0K,
}

# Returns theoretical lines according to the given temperature
def theory_lines(T):
    shift = alpha * T**2 / (T + beta)
    return {name: hc / (gap0[name] - shift + conf[name]) for name in conf}


# DATA
def read_spectra_suite(filepath):
    wl, it = [], []
    with open(filepath, 'r') as f:
        for line in f:
            if '>>>>>Begin Processed Spectral Data<<<<<' in line:
                break
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) >= 2:
                try:
                    wl.append(float(parts[0].replace(',', '.')))
                    it.append(float(parts[1].replace(',', '.')))
                except ValueError:
                    continue
    return np.array(wl), np.array(it)


wavelength, intensity = read_spectra_suite(FILEPATH)


# PEAK DETECTION
# Smooth filter to reduce noise
smooth = savgol_filter(intensity, window_length=5, polyorder=2)
# Find peaks using delta to neighbours
idx, props = find_peaks(smooth, prominence=MIN_PROMINENCE, width=1)
step = np.median(np.diff(wavelength))
fwhm_nm = props['widths'] * step

peaks = []
for i, w in zip(idx, fwhm_nm):
    peaks.append({'wl': wavelength[i], 'I': intensity[i], 'fwhm': w})

theory = theory_lines(T_MEAS)


# TABLE
print(f'\nTheory at T = {T_MEAS:.0f} K')
for n, lam in theory.items():
    print(f'  {n:20s} {lam:7.1f} nm   {hc/lam:.4f} eV')

print('\nDetected peaks')
print(f'  {"lambda (nm)":>11s} {"E (eV)":>8s} {"counts":>7s} {"FWHM (nm)":>9s}')
for p in peaks:
    print(f'  {p["wl"]:11.1f} {hc/p["wl"]:8.4f} {p["I"]:7.0f} {p["fwhm"]:9.1f}')


# PLOT
fig, ax = plt.subplots(figsize=(15, 7))
ax.plot(wavelength, intensity, 'b-', lw=0.8, label='measured')

ymax = intensity.max()
ax.set_ylim(-0.05 * ymax, 1.35 * ymax)

# theory lines (green dashed) with names at the top
cmap = plt.get_cmap('tab10')
for k, (name, lam) in enumerate(sorted(theory.items(), key=lambda kv: kv[1])):
    ax.axvline(lam, color='green', ls='--', lw=1.2)
    ax.text(lam, ymax * (1.30 - 0.06 * (k % 3)), f'{name}\n{lam:.1f} nm',
            color='green', fontsize=8, ha='center', va='top',
            bbox=dict(fc='white', ec='green', alpha=0.8, pad=1.5))

# measured peaks (red markers) with their wavelength and label
for k, p in enumerate(peaks):
    ax.plot(p['wl'], p['I'], 'rv', ms=7)
    ax.annotate(f'{p["wl"]:.1f} nm', (p['wl'], p['I']),
                xytext=(0, 8 + 10 * (k % 2)), textcoords='offset points',
                ha='center', fontsize=8, color='red')

ax.axvline(LASER_NM, color='gray', ls=':', lw=1.2)
ax.text(LASER_NM, ymax * 0.9, 'laser', rotation=90, color='gray', ha='right')

ax.plot([], [], 'rv', label='detected peaks')
ax.plot([], [], 'g--', label=f'theory at {T_MEAS:.0f} K')
ax.set_xlabel('Wavelength (nm)')
ax.set_ylabel('Intensity (counts)')
ax.set_title(f'Spectrum 1 - TD (theory at {T_MEAS:.0f} K)')
ax.grid(True, alpha=0.3)
ax.legend(loc='upper left')
plt.tight_layout()
plt.show()
