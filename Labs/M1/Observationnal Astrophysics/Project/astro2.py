# ===========================================
# IMPORT
# ===========================================
import os
import warnings
import numpy as np
import matplotlib.pyplot as plt
from astropy.wcs import FITSFixedWarning
import astropy.io.fits as pf

warnings.simplefilter('ignore', FITSFixedWarning)

# ===========================================
# FILEPATH
# ===========================================
script_dir = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(script_dir, '4-alpy_2021', '2021-11-18')
vizier_dir = os.path.join(script_dir, '4-Vizier', 'Vizier') 
fig_dir = os.path.join(script_dir, 'figures')
os.makedirs(fig_dir, exist_ok=True)

# ===========================================
# LOAD AND INSPECT 1D FITS
# ===========================================
with pf.open(os.path.join(data_dir, 'reduced', 'gamma_Cas_3_fw_s1d.fit')) as hdul_gam:
    print("GAMMA CAS HEADER")
    # Print the summary of every hdu block
    hdul_gam.info() 
    # Get the header of each block
    header_gam0 = hdul_gam[0].header # Empty PrimaryHDU
    header_gam1 = hdul_gam[1].header # Actual data (binTableHDU)
    # Print every HEADER properly
    print("HEADER OF HDU0 ==========")
    print(repr(header_gam0)) 
    print("HEADER OF HDU1 ==========")
    print(repr(header_gam1)) 
    
    # col 0 = lambda, col 1 = flux according to printed headers
    lam_gamma = hdul_gam[1].data['wavelength'] # col 0
    flux_gamma = hdul_gam[1].data['flux'] # col 1

with pf.open(os.path.join(data_dir, 'reduced', 'epsilon_Cas_3_fw_s1d.fit')) as hdul_eps:
    print("EPSILON CAS HEADER")
    hdul_eps.info()
    header_eps0 = hdul_eps[0].header
    header_eps1 = hdul_eps[1].header
    print("HEADER OF HDU0 ==========")
    print(repr(header_eps0))
    print("HEADER OF HDU1 ==========") 
    print(repr(header_eps1)) 
    
    lam_epsilon = hdul_eps[1].data['wavelength']
    flux_epsilon = hdul_eps[1].data['flux']

# Header display
def print_header(name, h0, h1):
    print(f"Parameters {name}")
    keywords = ['DATE-OBS', 'BUNIT', 'TTYPE1', 'TUNIT1', 'TTYPE2', 'TUNIT2', 'EXPOSURE']
    for kw in keywords:
        if kw in h0:
            print(f"[HDU0] {kw:10s} = {h0[kw]}")
        elif kw in h1:
            print(f"[HDU1] {kw:10s} = {h1[kw]}")

# Get exposure time 
e_time_eps = header_eps0['EXPOSURE']
e_time_gam = header_gam0['EXPOSURE']

# Normalized flux (electron/s)
flux_eps_norm = flux_epsilon/e_time_eps
flux_gam_norm = flux_gamma/e_time_gam


print_header("Gamma Cas", header_gam0, header_gam1)
print_header("Epsilon Cas", header_eps0, header_eps1) 

# ============================================
# PLOT
# ============================================
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True)

# Epsilon Cas (Reference)
ax1.plot(lam_epsilon, flux_eps_norm, color='tab:blue', lw=1)
ax1.set_title("Pre-calibrated spectrum of Epsilon Cas (Reference)")
ax1.set_ylabel(r"Flux $(e^{-}/s)$")
ax1.grid(True, alpha=0.3)

# Gamma Cas (Target)
ax2.plot(lam_gamma, flux_gam_norm, color='tab:red', lw=1)
ax2.set_title("Pre-calibrated spectrum of Gamma Cas (Target)")
ax2.set_xlabel("Wavelength (A)")
ax2.set_ylabel(r"Flux $(e^{-}/s)$")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Save as figure 1
fig.savefig(os.path.join(fig_dir, 'figure_1.png'))
plt.show()

# ============================================
# LOAD AND INSPECT VIZIER DATA
# ============================================

vizier_eps_path = os.path.join(vizier_dir, 'eps_flux_data.txt')
vizier_gam_path = os.path.join(vizier_dir, 'gam_flux_data.txt')

# Loading lambdas from vizier data (nm converted to Angstrom w/ *10)
lam_vizier_eps = np.loadtxt(vizier_eps_path, usecols=0, dtype=float, comments="#")*10
lam_vizier_gam =  np.loadtxt(vizier_gam_path, usecols=0, dtype=float, comments='#')*10

# Loading fluxs from vizier data ([mW/m²/cm] "per meter**2 of detector per cm of wl")
flux_vizier_eps = np.loadtxt(vizier_eps_path, usecols=1, dtype=float, comments='#')
flux_vizier_gam = np.loadtxt(vizier_gam_path, usecols=1, dtype=float, comments='#')

# Getting rid of the abnormal value in the flux data from Vizier (1e-10)
# Gamma has a first and last abnormal value
flux_vizier_gam_c = flux_vizier_gam[1:-1]
lam_vizier_gam_c = lam_vizier_gam[1:-1]
# Epsilon has a last abnormal value
flux_vizier_eps_c = flux_vizier_eps[:-1]
lam_vizier_eps_c = lam_vizier_eps[:-1]


# ============================================
# PLOT
# ============================================
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True)

# Epsilon Cas (Reference)
ax1.plot(lam_vizier_eps_c, flux_vizier_eps_c, color='tab:blue', lw=1)
ax1.set_title("Spectrum of Epsilon Cas (Vizier data)")
ax1.set_ylabel(r"Flux $(mW\cdot m^{2}\cdot cm^{-1})$")
ax1.grid(True, alpha=0.3)

# Gamma Cas (Target)
ax2.plot(lam_vizier_gam_c, flux_vizier_gam_c, color='tab:red', lw=1)
ax2.set_title("Spectrum of Gamma Cas (Vizier data)")
ax2.set_xlabel("Wavelength (A)")
ax2.set_ylabel(r"Flux $(mW\cdot m^{2}\cdot cm^{-1})$")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Save as figure 2
fig.savefig(os.path.join(fig_dir, 'figure_2.png'))
plt.show()

# Add a mask to cut out of bound values (so that both spectrum are on the same wavelength range)
# First, we check the range of each spectrum
print("Range [min/max] of the Vizier Epsilon spectrum :")
print(np.amin(lam_vizier_eps_c), np.amax(lam_vizier_eps_c))
print("Range [min/max] of our observed Epsilon spectrum :") 
print(np.amin(lam_epsilon), np.amax(lam_epsilon))
# Create the mask
mask = (lam_vizier_eps_c > np.amin(lam_epsilon))
lam_vizier_eps_c_masked = lam_vizier_eps_c[mask]
flux_vizier_eps_c_masked = flux_vizier_eps_c[mask]

# For each Vizier wavelength, find the closest matching wavelength in observed spectrum
lam_epsilon_corr_res = np.zeros_like(lam_vizier_eps_c_masked)
flux_eps_norm_corr_res = np.zeros_like(flux_vizier_eps_c_masked)
for i, lam in enumerate(lam_vizier_eps_c_masked):
    idx = np.argmin(np.abs(lam_epsilon - lam))
    lam_epsilon_corr_res[i] = lam_epsilon[idx]
    flux_eps_norm_corr_res[i] = flux_eps_norm[idx]


fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True)

# Epsilon Cas (Original)
ax1.plot(lam_epsilon, flux_eps_norm, color='tab:blue', lw=1)
ax1.set_title("Pre-calibrated spectrum of Epsilon Cas (Original)")
ax1.set_ylabel(r"Flux $(e^{-}/s)$")
ax1.grid(True, alpha=0.3)

# Gamma Cas (Target)
ax2.plot(lam_epsilon_corr_res, flux_eps_norm_corr_res, color='tab:blue', lw=1)
ax2.set_title("Pre-calibrated spectrum of Epsilon Cas (Sampling corrected)")
ax2.set_xlabel("Wavelength (A)")
ax2.set_ylabel(r"Flux $(e^{-}/s)$")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Save as figure 3
fig.savefig(os.path.join(fig_dir, 'figure_3.png'))
plt.show()

# Ratio
# Transfer function in [mW/m²/cm] / e⁻
transfer_fct_maybe = flux_vizier_eps_c_masked/flux_eps_norm_corr_res

fig, ax1 = plt.subplots(1, figsize=(11, 7), sharex=True)

# Epsilon Cas (Target)
ax1.plot(lam_epsilon_corr_res, transfer_fct_maybe, color='tab:blue', lw=1)
ax1.set_title("Transfer function using sampling corrected spectrum")
ax1.set_xlabel("Wavelength (A)")
ax1.set_ylabel(r"Transfer function (maybe)")
ax1.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Save as figure 4
fig.savefig(os.path.join(fig_dir, 'figure_4.png'))
plt.show()

# ============================================
# PLAN :
# The sampling correction seems to be effective, however, it is not the only issue
# Obviously, we have unwanted peaks on the transfer function, it is probably due to a resolution mismatch  between the two instruments
# Try to fit on the initial spectrum so that we get rid of the peaks, and then these peaks should disappear ?
# Maybe try to fit on flux_eps_norm_corr_res ?
# OKEY
# First, we fit the original spectrum lam_epsilon to a polyfit
# Then we get rid of the peaks by masking them (identifying the peaks by how far they are from the first fit value)
# Then we refit on the masked spectrum
# ============================================


# First polyfit
deg = 11
fit_fct_1 = np.polyfit(lam_epsilon, flux_eps_norm, deg=deg)
fit_flux = np.polyval(fit_fct_1, lam_epsilon)

# First fit residu
resid = flux_eps_norm - fit_flux 
sigma = 1.6*np.std(resid)

# First mask (2 sigma treshold)
fit_mask = (np.abs(resid) < sigma)

# Second fit
fit_fct_2 = np.polyfit(lam_epsilon[fit_mask], flux_eps_norm[fit_mask], deg=deg)
fit_flux_2 = np.polyval(fit_fct_2, lam_epsilon)

resid2 = flux_eps_norm - fit_flux_2
sigma2 = 1.6*np.std(resid2)

# Second mask (2 sigma treshold)
fit_mask2 = (np.abs(resid2) < sigma2) & fit_mask

# Third fit
fit_fct_3 = np.polyfit(lam_epsilon[fit_mask2], flux_eps_norm[fit_mask2], deg=deg)
fit_flux_3 = np.polyval(fit_fct_3, lam_epsilon)

resid3 = flux_eps_norm - fit_flux_3
sigma3 = 2*np.std(resid3)


fig, axes = plt.subplots(2, 2, figsize=(14, 8), sharex=True, sharey='row',
                         gridspec_kw={'height_ratios': [3, 1], 'hspace': 0.08, 'wspace': 0.05})

fits = [
    ("First fit (all points)", fit_flux, resid, sigma, np.zeros(len(lam_epsilon), dtype=bool)),
    ("Third fit (second mask)", fit_flux_3, resid3, sigma3, ~fit_mask2),
]

for col, (title, fit, res, sig, masked) in enumerate(fits):
    ax_top, ax_bot = axes[0, col], axes[1, col]

    # Spectrum and fit
    ax_top.plot(lam_epsilon, flux_eps_norm, color='tab:blue', lw=1, label='Observed spectrum')
    ax_top.plot(lam_epsilon, fit, color='tab:green', lw=1.5, label=f'Polynomial fit (deg={deg})')
    if np.any(masked):
        ax_top.plot(lam_epsilon[masked], flux_eps_norm[masked], 'k.', ms=2, label='Masked points')
    ax_top.set_title(title)
    ax_top.grid(True, alpha=0.3)
    ax_top.legend(loc='upper right')

    # Residuals
    ax_bot.plot(lam_epsilon[~masked], res[~masked], color='tab:blue', marker='.', ms=2, linestyle='')
    ax_bot.axhline(0, color='k', lw=0.8)
    ax_bot.axhline(sig, color='tab:red', lw=1, linestyle='--', label=f'$\\pm\\sigma$ = {sig:.1f}')
    ax_bot.axhline(-sig, color='tab:red', lw=1, linestyle='--')
    ax_bot.set_xlabel("Wavelength (A)")
    ax_bot.grid(True, alpha=0.3)
    ax_bot.legend(loc='upper right')

axes[0, 0].set_ylabel(r"Flux $(e^{-}/s)$")
axes[1, 0].set_ylabel("Residuals")

fig.suptitle("Epsilon Cas: first vs second polynomial fit")

# Save as figure 5
fig.savefig(os.path.join(fig_dir, 'figure_5.png'), dpi=200, bbox_inches='tight')
plt.show()