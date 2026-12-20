# ===========================================
# IMPORT
# ===========================================
import os
import warnings
import itertools
import numpy as np
import matplotlib.pyplot as plt
from astropy.wcs import FITSFixedWarning
import astropy.io.fits as pf
from numpy.polynomial import Polynomial
from astropy.time import Time
import astropy.units as u
from astropy.coordinates import EarthLocation
from astroplan import Observer
from astroplan import FixedTarget
import matplotlib.dates as mdates
from astroplan.plots import plot_finder_image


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
    sigma_gamma = hdul_gam[1].data.field(2) # col 2 = uncertainty (selected by index, check name in printed header)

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
    sigma_epsilon = hdul_eps[1].data.field(2) # col 2 = uncertainty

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

# Uncertainties, normalized the same way (electron/s)
sig_eps_norm = sigma_epsilon/e_time_eps
sig_gam_norm = sigma_gamma/e_time_gam


print_header("Gamma Cas", header_gam0, header_gam1)
print_header("Epsilon Cas", header_eps0, header_eps1) 

# ============================================
# PLOT
# ============================================
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True)

# Epsilon Cas (Reference)
ax1.plot(lam_epsilon, flux_eps_norm, color='tab:blue', lw=1, label='Flux')
ax1.fill_between(lam_epsilon, flux_eps_norm - sig_eps_norm, flux_eps_norm + sig_eps_norm,
                 color='tab:blue', alpha=0.3, lw=0, label=r'$\pm 1\sigma$')
ax1.set_title("Pre-calibrated spectrum of Epsilon Cas (Reference)")
ax1.set_ylabel(r"Flux $(e^{-}/s)$")
ax1.grid(True, alpha=0.3)
ax1.legend(loc='upper right')

# Gamma Cas (Target)
ax2.plot(lam_gamma, flux_gam_norm, color='tab:red', lw=1, label='Flux')
ax2.fill_between(lam_gamma, flux_gam_norm - sig_gam_norm, flux_gam_norm + sig_gam_norm,
                 color='tab:red', alpha=0.3, lw=0, label=r'$\pm 1\sigma$')
ax2.set_title("Pre-calibrated spectrum of Gamma Cas (Target)")
ax2.set_xlabel("Wavelength (A)")
ax2.set_ylabel(r"Flux $(e^{-}/s)$")
ax2.grid(True, alpha=0.3)
ax2.legend(loc='upper right')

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

# ============================================
# CONTINUUM FITS OF EPSILON CAS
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
deg = 6
nsig = 3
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
        good &= np.abs(resid) < nsig * np.std(resid[good])
        p = Polynomial.fit(lam[good], flux[good], deg)

    fit = p(lam)
    res = flux - fit
    res_g = res[good]
    std_res = np.std(res_g)
    sig = nsig * std_res
    rmse = np.sqrt(np.mean((res_g)**2))
    ratio = rmse/np.std(flux[good]) # should be close to 0
    r2 = 1 - np.sum(res_g**2) / np.sum((flux[good] - np.mean(flux[good]))**2) # should be close to 1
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

# ============================================
# CONTINUUM FIT OF THE VIZIER EPSILON CAS
# ============================================
viz_windows = [
    (3960, 3990),   
    (4015, 4035),   
    (4090, 4140),  
    (4325, 4350),   
    (4860, 4890),   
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


# ============================================
# TRANSFER FUNCTION AND CALIBRATED GAMMA CAS
# ============================================

# Transfer function from the ratio of the two fits
R = P_viz(lam_obs) / P_obs(lam_obs)

fig, ax = plt.subplots(figsize=(11, 7))

ax.plot(lam_obs, R, color='tab:red', lw=2, label=r'$P_{\rm viz}/P_{\rm obs}$')
ax.set_title("Transfer function: ratio of fits")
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
# UNCERTAINTY OF CALIBRATED GAMMA CAS
# ============================================
# --------------------------------------------------------------------------
# PART A : STATISTICAL ERROR FROM THE COVARIANCE MATRIX OF THE FIT
# --------------------------------------------------------------------------
# covariance matrix computation from Claude bcs apparently polynomial.fit doesn't compute it naturally ......... :(

def fit_band(P, lam, flux, good, lam_eval, sigma=None):
    deg_ = P.degree()
    off, sc = P.mapparms()                          # x_scaled = off + sc * lam
    A = np.vander((off + sc * lam)[good], deg_ + 1, increasing=True)

    if sigma is None:
        res = flux[good] - P(lam[good])
        dof = good.sum() - (deg_ + 1)               # degrees of freedom
        s2 = res @ res / dof                        # residual variance
        C = s2 * np.linalg.inv(A.T @ A)
    else:
        w = 1.0 / sigma[good]**2
        C = np.linalg.inv(A.T @ (A * w[:, None]))   # inv(A^T W A)

    V = np.vander(off + sc * lam_eval, deg_ + 1, increasing=True)
    return np.sqrt(np.einsum('ij,jk,ik->i', V, C, V))   # sigma of the fitted curve

# Relative uncertainty of P_obs on the Gamma Cas wavelength grid
sig_Pobs_resid = fit_band(P_obs, lam_obs, flux_obs, good_obs, lam_g)
sig_Pobs_noise = fit_band(P_obs, lam_obs, flux_obs, good_obs, lam_g, sigma=sig_eps_norm[obs])
rel_stat = sig_Pobs_resid / P_obs(lam_g)            # used below (more conservative)
rel_stat_noise = sig_Pobs_noise / P_obs(lam_g)      # photon-noise-only, for comparison

# Vizier treated as exact -> no P_viz term. Relative error of T from the fit = rel_stat.
print(f"[A] fit covariance, residual-based : median {100*np.median(rel_stat):.3f} %, "
      f"max {100*rel_stat.max():.3f} %")
print(f"[A] fit covariance, pixel noise only: median {100*np.median(rel_stat_noise):.3f} %, "
      f"max {100*rel_stat_noise.max():.3f} %")


# --------------------------------------------------------------------------
# PART B : MODEL ERROR FROM THE SPREAD OVER ANALYSIS VARIANTS
# --------------------------------------------------------------------------
# variability of the model 
#   - degree of the observed fit  : deg-1, deg, deg+1
#   - degree of the Vizier fit    : deg-1, deg, deg+1  
#   - clipping level (nsig)       : 2.5, 3, 4
# The line windows are kept fixed (chosen by eye, not varied here).
# The standard deviation over the variants is the model uncertainty. 
def transfer_variant(deg_obs, deg_viz, nsig_):
    Po, *_ = fit_continuum(lam_obs, flux_obs, eps_line_windows, deg=deg_obs, nsig=nsig_)
    Pv, *_ = fit_continuum(lam_vizier_eps_c_masked, flux_vizier_eps_c_masked,
                           viz_windows, deg=deg_viz, nsig=nsig_)
    return Pv(lam_g) / Po(lam_g)

# our actual transfer function for std computation
T_ref = P_viz(lam_g) / P_obs(lam_g)                 

T_all = np.array([
    transfer_variant(d_o, d_v, ns)
    # 27 variants
    for d_o, d_v, ns in itertools.product((deg - 1, deg, deg + 1), (deg - 1, deg, deg + 1), (2.5, 3, 4))
    ])                           

rel_model = T_all.std(axis=0) / T_ref             
print(f"[B] variants spread of T : median {100*np.median(rel_model):.2f} %, "
      f"max {100*rel_model.max():.2f} % at {lam_g[np.argmax(rel_model)]:.0f} A")


# --------------------------------------------------------------------------
# PART C : PIXEL NOISE OF GAMMA CAS + COMBINATION
# --------------------------------------------------------------------------
# Relative pixel noise of the Gamma Cas spectrum (using uncertainty from obvs data
rel_gam = sig_gam_norm[g] / flux_gam_norm[g]

# Combination in quadrature (independent sources):
#   (sigma_F / F)^2 = rel_gam^2 + rel_stat^2 + rel_model^2
# rel_stat and rel_model come from smooth curves, so they are the SAME
# systematic shift for neighbouring pixels. Do not average them down when binning
# or integrating the spectrum. rel_gam, on the other hand, does average down.
# The Rayleigh correction multiplies the flux by a known factor, so these relative
# errors apply unchanged to flux_gam_cal_R.
rel_total = np.sqrt(rel_gam**2 + rel_stat**2 + rel_model**2)
sig_cal = flux_gam_cal * rel_total

print(f"[C] Gamma Cas pixel noise         : median {100*np.median(rel_gam):.3f} %")
print(f"[total] median {100*np.median(rel_total):.2f} %, max {100*rel_total.max():.2f} %")

fig, ax = plt.subplots(figsize=(10, 9))

# calibrated spectrum with the total band
ax.plot(lam_g, flux_gam_cal, color='tab:red', lw=1, label='Gamma Cas, calibrated')
ax.fill_between(lam_g, flux_gam_cal - sig_cal, flux_gam_cal + sig_cal, color='tab:red', alpha=0.3, lw=0, label=r'$\pm 1\sigma$ (total)')
ax.set_xlabel("Wavelength (A)")
ax.set_ylabel(r"Flux $(mW\,m^{-2}\,cm^{-1})$")
ax.grid(True, alpha=0.3)
ax.legend(loc='upper right')

plt.tight_layout()
fig.savefig(os.path.join(fig_dir, 'figure_11.png'), dpi=200, bbox_inches='tight')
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
delta_X = X_gam_obs - X_eps_obs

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


# Rayleigh-only extinction, mag/airmass (Hansen & Travis 1974)
def k_rayleigh(lam_A, P_ratio=1.0):
    lam_um = lam_A / 1e4
    tau_R = 0.008569 * lam_um**-4 * (1 + 0.0113*lam_um**-2 + 0.00013*lam_um**-4)
    return 1.086 * tau_R * P_ratio

# Correction factor and corrected flux
k_R = k_rayleigh(lam_g)
ext_corr_R = 10**(0.4 * k_R * delta_X)
flux_gam_cal_R = flux_gam_cal * ext_corr_R

print(f"Correction at {lam_g.min():.0f} A: {100*(ext_corr_R[0]-1):+.2f} %")
print(f"Correction at {lam_g.max():.0f} A: {100*(ext_corr_R[-1]-1):+.2f} %")

# Plot
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
ax1.plot(lam_g, k_R, color='tab:blue')
ax1.set_ylabel(r"$k_R$ (mag/airmass)")
ax1.set_title("Rayleigh extinction and resulting correction")
ax1.grid(True, alpha=0.3)

ax2.plot(lam_g, 100*(ext_corr_R - 1), color='tab:red')
ax2.set_ylabel("Correction (%)")
ax2.set_xlabel("Wavelength (A)")
ax2.grid(True, alpha=0.3)
fig.savefig(os.path.join(fig_dir, 'figure_10.png'), dpi=200, bbox_inches='tight')
plt.show()

# Compare before/after against Vizier
fig, ax = plt.subplots(figsize=(11, 7))
ax.plot(lam_g, flux_gam_cal, color='tab:red', lw=1, label='Calibrated, no extinction correction')
ax.plot(lam_g, flux_gam_cal_R, color='tab:green', lw=1, label='Calibrated + Rayleigh correction')
ax.plot(lam_vizier_gam_c[vg], flux_vizier_gam_c[vg], color='k', lw=1.5, marker='.', ms=3, label='Gamma Cas (Vizier)')
ax.set_xlabel("Wavelength (A)")
ax.set_ylabel(r"Flux $(mW\,m^{-2}\,cm^{-1})$")
ax.legend(loc='upper right')
ax.grid(True, alpha=0.3)
plt.show()


def bin_average(lam, flux, centers, width=50.0):
    out = np.full(centers.size, np.nan)
    for i, c in enumerate(centers):
        m = np.abs(lam - c) <= width / 2
        if m.any():
            out[i] = flux[m].mean()
    return out

c = lam_vizier_eps_c_masked
eps_b = bin_average(lam_epsilon, flux_eps_norm, c)
gam_b = bin_average(lam_gamma, flux_gam_norm, c)
viz_gam = np.interp(c, lam_vizier_gam_c, flux_vizier_gam_c)
double_ratio = (gam_b / eps_b) / (viz_gam / flux_vizier_eps_c_masked)

plt.plot(c, double_ratio, marker='.')
plt.axhline(1, color='k', lw=0.8)
plt.xlabel("Wavelength (A)")
plt.ylabel("Observed Gamma/Epsilon over Vizier Gamma/Epsilon")
plt.show()

# ============================================
# FINAL COMPARISON PLOT (WITH UNCERTAINTIES)
# ============================================
sig_cal_R = flux_gam_cal_R * rel_total

fig, ax = plt.subplots(figsize=(11, 7))

# 1. Uncorrected calibrated spectrum (no uncertainty band)
ax.plot(lam_g, flux_gam_cal, color='tab:red', lw=1, alpha=0.75,
        label='Calibrated (no extinction correction)')

# 2. Rayleigh-corrected calibrated spectrum + ±1σ uncertainty band
ax.plot(lam_g, flux_gam_cal_R, color='tab:green', lw=1.2,
        label='Calibrated + Rayleigh correction')
ax.fill_between(lam_g, flux_gam_cal_R - sig_cal_R, flux_gam_cal_R + sig_cal_R,
                color='tab:green', alpha=0.25, lw=0,
                label=r'$\pm 1\sigma$ (Rayleigh-corrected)')

# 3. Vizier reference spectrum
ax.plot(lam_vizier_gam_c[vg], flux_vizier_gam_c[vg], color='k', lw=1.5,
        marker='.', ms=3, label='Gamma Cas (Vizier)')

ax.set_title("Flux-calibrated spectrum of Gamma Cas: extinction & uncertainty comparison")
ax.set_xlabel("Wavelength (A)")
ax.set_ylabel(r"Flux $(mW\,m^{-2}\,cm^{-1})$")
ax.grid(True, alpha=0.3)
ax.legend(loc='upper right')

plt.tight_layout()
fig.savefig(os.path.join(fig_dir, 'figure_12.png'), dpi=200, bbox_inches='tight')
plt.show()


# ============================================
# SIDE-BY-SIDE EPSILON CAS CONTINUUM FITS
# ============================================
fig, axes = plt.subplots(
    2, 2, figsize=(14, 8), sharex=True,
    gridspec_kw={'height_ratios': [3, 1], 'hspace': 0.08, 'wspace': 0.15}
)

panels = [
    (
        lam_obs, flux_obs, fit_final, res_final, sig_final, ~good_obs,
        eps_line_windows, r2_final, ratio_final,
        'Observed spectrum', r"Flux $(e^{-}/s)$", None, 2
    ),
    (
        lam_vizier_eps_c_masked, flux_vizier_eps_c_masked, fit_v, res_v, sig_v, ~good_viz,
        viz_windows, r2_v, ratio_v,
        'Vizier spectrum', r"Flux $(mW\,m^{-2}\,cm^{-1})$", '.', 3
    ),
]

for col, (lam, flux, fit, res, sig, masked, windows, r2, ratio, spec_lbl, ylabel, marker, ms) in enumerate(panels):
    ax_top, ax_bot = axes[0, col], axes[1, col]

    # Spectrum and polynomial fit
    ax_top.plot(lam, flux, color='tab:blue', lw=1, marker=marker, ms=ms, label=spec_lbl)
    ax_top.plot(
        lam, fit, color='tab:green', lw=1.5,
        label=f'Polynomial fit (deg={deg}), (R²={round(r2, 3)}), (Ratio={round(ratio, 3)})'
    )
    if np.any(masked):
        ax_top.plot(lam[masked], flux[masked], 'k.', ms=ms, label='Masked points')

    ax_top.set_ylabel(ylabel)
    ax_top.grid(True, alpha=0.3)

    # Shaded line windows on both panels
    for k, (lo, hi) in enumerate(windows):
        ax_top.axvspan(lo, hi, color='tab:orange', alpha=0.25, lw=0, label='Line windows' if k == 0 else None)
        ax_bot.axvspan(lo, hi, color='tab:orange', alpha=0.25, lw=0)
    ax_top.legend(loc='upper right')

    # Residuals
    ax_bot.plot(lam[~masked], res[~masked], color='tab:blue', marker='.', ms=ms, linestyle='')
    ax_bot.axhline(0, color='k', lw=0.8)
    ax_bot.axhline(sig, color='tab:red', lw=1, linestyle='--', label=f'$\\pm{nsig}\\sigma$ = {sig:.1f}')
    ax_bot.axhline(-sig, color='tab:red', lw=1, linestyle='--')
    ax_bot.set_xlabel("Wavelength (A)")
    ax_bot.set_ylabel("Residuals")
    ax_bot.grid(True, alpha=0.3)
    ax_bot.legend(loc='upper right')

fig.savefig(os.path.join(fig_dir, 'figure_12.png'), dpi=200, bbox_inches='tight')
plt.show()


# ============================================
# SIDE-BY-SIDE TRANSFER FUNCTION & CALIBRATED GAMMA CAS
# ============================================
fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(14, 6), sharex=True,
    gridspec_kw={'wspace': 0.15}
)

# Left: Transfer function
ax1.plot(lam_obs, R, color='tab:red', lw=2, label=r'$P_{\rm viz}/P_{\rm obs}$')
ax1.set_xlabel("Wavelength (A)")
ax1.set_ylabel(r"Transfer function $(mW\,m^{-2}\,cm^{-1}) / (e^{-}/s)$")
ax1.grid(True, alpha=0.3)
ax1.legend(loc='upper right')

# Right: First application to Gamma Cas (uncorrected) vs Vizier
ax2.plot(lam_g, flux_gam_cal, color='tab:red', lw=1, label='Gamma Cas (FdS)')
ax2.plot(lam_vizier_gam_c[vg], flux_vizier_gam_c[vg], color='orange', lw=1.5, marker='.', ms=3, label='Gamma Cas (Vizier)')
ax2.set_xlabel("Wavelength (A)")
ax2.set_ylabel(r"Flux $(mW\,m^{-2}\,cm^{-1})$")
ax2.grid(True, alpha=0.3)
ax2.legend(loc='upper right')

fig.savefig(os.path.join(fig_dir, 'figure_13.png'), dpi=200, bbox_inches='tight')
plt.show()

