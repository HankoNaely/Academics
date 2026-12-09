# ===========================================
# IMPORT
# ===========================================
import os
import warnings
import numpy as np
import matplotlib.pyplot as plt
from astropy.wcs import FITSFixedWarning
import astropy.io.fits as pf
from numpy.polynomial import Polynomial
from astropy.time import Time
from astroplan.plots import plot_airmass
import astropy.units as u
from astropy.coordinates import EarthLocation
from astroplan import Observer
from astroplan import FixedTarget
import matplotlib.dates as mdates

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
ax2.set_xlabel("Wavelength (A)h")
ax2.set_ylabel(r"Flux $(mW\cdot m^{2}\cdot cm^{-1})$")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Save as figure 2
fig.savefig(os.path.join(fig_dir, 'figure_2.png'))
plt.show()

# Add a mask to cut out of bound values (so that both spectrum are on the same wavelength range)
# First, we ccan check the range of each spectrum
print("Range [min/max] of the Vizier Epsilon spectrum :")
print(np.amin(lam_vizier_eps_c), np.amax(lam_vizier_eps_c))
print("Range [min/max] of our observed Epsilon spectrum :") 
print(np.amin(lam_epsilon), np.amax(lam_epsilon))

# Get common min and max lambda bounds
lam_min = max(lam_epsilon.min(), lam_vizier_eps_c.min())
lam_max = min(lam_epsilon.max(), lam_vizier_eps_c.max())
# Observed mask
obs = (lam_epsilon >= lam_min) & (lam_epsilon <= lam_max)
# Vizier mask
viz = (lam_vizier_eps_c >= lam_min) & (lam_vizier_eps_c <= lam_max)

# Crop vizier using the mask
lam_vizier_eps_c_masked = lam_vizier_eps_c[viz]
flux_vizier_eps_c_masked = flux_vizier_eps_c[viz]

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

# band around known lines, masked from the start, tuned by eye.
eps_line_windows = [
    (3960, 3980),      
    (4085, 4115),   
    (4330, 4355),
    (4380, 4400),   
    (4460, 4490),   
    (4850, 4880),      
    (6550, 6580),   
    (6860, 6905),      
]

# Cropped observed spectrum (the arrays the fits use)
lam_obs = lam_epsilon[obs]
flux_obs = flux_eps_norm[obs]

# Polynomial fit function
deg = 7
nsig = 1.6
n_iter = 3

def fit_continuum(lam, flux, windows, deg=deg, nsig=nsig, n_iter=n_iter):
    # empty boolean mask to be filled using windows first
    line_mask = np.zeros_like(lam, dtype=bool)
    for lo, hi in windows:
        line_mask |= (lam > lo) & (lam < hi)
    # first fit, all points
    p = Polynomial.fit(lam, flux, deg)            
    good = ~line_mask
    # refit n_iter time using the nsig*std as threshold on residus
    for _ in range(n_iter):
        resid = flux - p(lam)
        good &= np.abs(resid) < nsig * np.std(resid)
        p = Polynomial.fit(lam[good], flux[good], deg)

    fit = p(lam)
    res = flux - fit
    std_res = np.std(res)
    sig = nsig * std_res
    rmse = np.sqrt(np.mean((res)**2))
    ratio = rmse/np.std(flux) # should be close to 0
    r2 = 1 - np.sum(res**2) / np.sum((flux - np.mean(flux))**2) # should be close to 1
    return p, good, fit, res, sig, rmse, r2, ratio

# RMSE COMPARISON
fig, ax = plt.subplots(figsize=(11, 7))
rnge = range(1,15)
rmses = []

for d in rnge:
    _, _, _, _, _, rmse, _, _, = fit_continuum(lam_obs, flux_obs, eps_line_windows, deg=d)
    rmses.append(rmse)
    
ax.loglog(rnge, rmses, linestyle='--', color='tab:blue', marker='o')
ax.set_title("RMSE function of the degree of the fit")
ax.set_ylabel("RMSE")
ax.set_xlabel('Degree')
ax.grid(True, which="both", alpha=0.3)

fig.savefig(os.path.join(fig_dir, 'figure_4_5.png'), dpi=200, bbox_inches='tight')
plt.show()


# Final fit: windows + n_iter clipping rounds
P_obs, good_obs, fit_final, res_final, sig_final, rmse_final, r2_final, ratio_final = fit_continuum(lam_obs, flux_obs, eps_line_windows)

# First fit! all points, no windows, no clipping (n_iter=0)
P_first, _, fit_first, res_first, sig_first, rmse_first, r2_first, ratio_first = fit_continuum(lam_obs, flux_obs, [], n_iter=0)


fig, axes = plt.subplots(2, 2, figsize=(14, 8), sharex=True, sharey='row', gridspec_kw={'height_ratios': [3, 1], 'hspace': 0.08, 'wspace': 0.05})

fits = [
    ("First fit (all points)", fit_first, res_first, sig_first, np.zeros(len(lam_obs), dtype=bool), r2_first, ratio_first),
    ("Final fit (line windows + clipping)", fit_final, res_final, sig_final, ~good_obs, r2_final, ratio_final),
]

for col, (title, fit, res, sig, masked, r2, ratio) in enumerate(fits):
    ax_top, ax_bot = axes[0, col], axes[1, col]

    # Spectrum and fit
    ax_top.plot(lam_obs, flux_obs, color='tab:blue', lw=1, label='Observed spectrum')
    ax_top.plot(lam_obs, fit, color='tab:green', lw=1.5, label=f'Polynomial fit (deg={deg}), (R²={round(r2,3)}), (Ratio={round(ratio,3)})')
    if np.any(masked):
        ax_top.plot(lam_obs[masked], flux_obs[masked], 'k.', ms=2, label='Masked points')
    ax_top.set_title(title)
    ax_top.grid(True, alpha=0.3)

    # Shaded line windows on both panels
    for k, (lo, hi) in enumerate(eps_line_windows):
        ax_top.axvspan(lo, hi, color='tab:orange', alpha=0.25, lw=0, label='Line windows' if k == 0 else None)
        ax_bot.axvspan(lo, hi, color='tab:orange', alpha=0.25, lw=0)
    ax_top.legend(loc='upper right')

    # Residuals
    ax_bot.plot(lam_obs[~masked], res[~masked], color='tab:blue', marker='.', ms=2, linestyle='')
    ax_bot.axhline(0, color='k', lw=0.8)
    ax_bot.axhline(sig, color='tab:red', lw=1, linestyle='--', label=f'$\\pm{nsig}\\sigma$ = {sig:.1f}')
    ax_bot.axhline(-sig, color='tab:red', lw=1, linestyle='--')
    ax_bot.set_xlabel("Wavelength (A)")
    ax_bot.grid(True, alpha=0.3)
    ax_bot.legend(loc='upper right')

axes[0, 0].set_ylabel(r"Flux $(e^{-}/s)$")
axes[1, 0].set_ylabel("Residuals")

fig.suptitle("Epsilon Cas: first fit vs final fit")

# Save as figure 5 
fig.savefig(os.path.join(fig_dir, 'figure_5.png'), dpi=200, bbox_inches='tight')
plt.show()

# Vizier windows if necessary
viz_windows = [
]

# Fit
P_viz, good_viz, fit_v, res_v, sig_v, rmse_v, r2_v, ratio_v = fit_continuum(lam_vizier_eps_c_masked, flux_vizier_eps_c_masked, viz_windows)

# How many points do we have to work with??
print(f"Vizier points: {len(lam_vizier_eps_c_masked)}, kept in final fit: {good_viz.sum()}")

fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10, 8), sharex=True, gridspec_kw={'height_ratios': [3, 1], 'hspace': 0.08})

ax_top.plot(lam_vizier_eps_c_masked, flux_vizier_eps_c_masked, color='tab:blue', lw=1, marker='.', ms=3, label='Vizier spectrum')
ax_top.plot(lam_vizier_eps_c_masked, fit_v, color='tab:green', lw=1.5, label=f'Polynomial fit (deg={deg}), (R²={round(r2_v,3)}), (Ratio={round(ratio_v,3)})')
ax_top.plot(lam_vizier_eps_c_masked[~good_viz], flux_vizier_eps_c_masked[~good_viz], 'k.', ms=3, label='Masked points')

for k, (lo, hi) in enumerate(viz_windows):
    ax_top.axvspan(lo, hi, color='tab:orange', alpha=0.25, lw=0, label='Line windows' if k == 0 else None)
    ax_bot.axvspan(lo, hi, color='tab:orange', alpha=0.25, lw=0)

ax_top.set_title("Epsilon Cas (Vizier): polynomial fit")
ax_top.set_ylabel(r"Flux $(mW\,m^{-2}\,cm^{-1})$")
ax_top.grid(True, alpha=0.3)
ax_top.legend(loc='upper right')

ax_bot.plot(lam_vizier_eps_c_masked[good_viz], res_v[good_viz], color='tab:blue', marker='.', ms=3, linestyle='')
ax_bot.axhline(0, color='k', lw=0.8)
ax_bot.axhline(sig_v, color='tab:red', lw=1, linestyle='--', label=f'$\\pm{nsig}\\sigma$')
ax_bot.axhline(-sig_v, color='tab:red', lw=1, linestyle='--')
ax_bot.set_xlabel("Wavelength (A)")
ax_bot.set_ylabel("Residuals")
ax_bot.grid(True, alpha=0.3)
ax_bot.legend(loc='upper right')
 
# Save as figure 6
fig.savefig(os.path.join(fig_dir, 'figure_6.png'), dpi=200, bbox_inches='tight')
plt.show()


# Transfer function from the ratio of the two fits
R = P_viz(lam_obs) / P_obs(lam_obs)

# R evaluated at the points of the maybe-maybe not ratio, for proper comparison
R_at_first = P_viz(lam_epsilon_corr_res) / P_obs(lam_epsilon_corr_res)
rel_diff = (transfer_fct_maybe - R_at_first) / R_at_first

fig, ax = plt.subplots(figsize=(11, 7))

ax.plot(lam_epsilon_corr_res, transfer_fct_maybe, color='tab:blue', lw=1, label='First try: Vizier / observed (point by point)')
ax.plot(lam_obs, R, color='tab:red', lw=2, label=r'$P_{\rm viz}/P_{\rm obs}$')
ax.set_title("Transfer function: ratio of fits vs first try")
ax.set_ylabel(r"Transfer function $(mW\,m^{-2}\,cm^{-1}) / (e^{-}/s)$")
ax.set_xlabel('Wavelengths (A)')
ax.grid(True, alpha=0.3)
ax.legend(loc='upper right')

fig.savefig(os.path.join(fig_dir, 'figure_7.png'), dpi=200, bbox_inches='tight')
plt.show()



# Gamma Cas, restricted to the range where R is defined
g = (lam_gamma >= lam_min) & (lam_gamma <= lam_max)
lam_g = lam_gamma[g]
flux_gam_cal = flux_gam_norm[g] * P_viz(lam_g) / P_obs(lam_g)

# Vizier Gamma Cas over the same range, for comparison
vg = (lam_vizier_gam_c >= lam_min) & (lam_vizier_gam_c <= lam_max)

fig, ax = plt.subplots(figsize=(11, 7))
ax.plot(lam_g, flux_gam_cal, color='tab:red', lw=1, label='Gamma Cas, calibrated (target obs)')
ax.plot(lam_vizier_gam_c[vg], flux_vizier_gam_c[vg], color='k', lw=1.5, marker='.', ms=3, label='Gamma Cas (Vizier)')
ax.set_title("Flux-calibrated spectrum of Gamma Cas")
ax.set_xlabel("Wavelength (A)")
ax.set_ylabel(r"Flux $(mW\,m^{-2}\,cm^{-1})$")
ax.grid(True, alpha=0.3)
ax.legend(loc='upper right')

# Save as fgure 8
plt.tight_layout()
fig.savefig(os.path.join(fig_dir, 'figure_8.png'), dpi=200, bbox_inches='tight')
plt.show()

# ============================================
# AIRMASS & DIFFERENTIAL EXTINCTION CHECK
# ============================================
loc = EarthLocation(lat='43d36m00s', lon='3d53m00s')  
ObsFdS = Observer(location=loc, name="ObsFdS", timezone="Europe/Paris")
gam_cas = FixedTarget.from_name('gam Cas')
eps_cas = FixedTarget.from_name('eps Cas')

# Midpoint times
t0_eps = Time(header_eps0['DATE-OBS'], scale='utc')
t1_eps = Time(header_eps0['DATE-END'], scale='utc')
t_eps = t0_eps + (t1_eps - t0_eps) * 0.5

t0_gam = Time(header_gam0['DATE-OBS'], scale='utc')
t1_gam = Time(header_gam0['DATE-END'], scale='utc')
t_gam = t0_gam + (t1_gam - t0_gam) * 0.5

# Exact airmass at each observation midpoint
X_gam_obs = ObsFdS.altaz(t_gam, gam_cas).secz.value
X_eps_obs = ObsFdS.altaz(t_eps, eps_cas).secz.value
delta_X = abs(X_gam_obs - X_eps_obs)

print(f"Gamma Cas   ({t_gam.strftime('%H:%M:%S')} UTC) -> Airmass = {X_gam_obs:.4f}")
print(f"Epsilon Cas ({t_eps.strftime('%H:%M:%S')} UTC) -> Airmass = {X_eps_obs:.4f}")
print(f"Delta Airmass (X_gam - X_eps) = {delta_X:+.4f}")

# Plot airmass curves 
time = t_gam + (t_eps - t_gam) * 0.5 + np.linspace(-6, 6, 100) * u.hour

fig, ax = plt.subplots(figsize=(10, 6))

for target, color, t_obs, X_obs in [
    (gam_cas, 'tab:red',  t_gam, X_gam_obs),
    (eps_cas, 'tab:blue', t_eps, X_eps_obs),
]:
    X = ObsFdS.altaz(time, target).secz.value
    X = np.where((X > 0) & (X < 3), X, np.nan)
    ax.plot(time.datetime, X, color=color, lw=1.5, label=f"{target.name} (X = {X_obs:.3f})")
    ax.axvline(t_obs.datetime, color=color, ls='--', lw=0.9, alpha=0.8)
    ax.plot(t_obs.datetime, X_obs, marker='o', color=color, markersize=6)

ax.set_ylim(3, 1)
ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
ax.set_xlabel('Time (UTC)')
ax.set_ylabel('Airmass (sec z)')
ax.set_title(f'Airmass curves ($\\Delta X = {delta_X:+.4f}$)')
ax.grid(True, alpha=0.3)
ax.legend(loc='upper right')
fig.savefig(os.path.join(fig_dir, 'figure_9.png'), dpi=200, bbox_inches='tight')
plt.show()

'''
# compute the incertitude on the transfer function
# compute the delta between vizier curve and our transfer function * gamma
'''