import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from scipy.integrate import solve_ivp
import scipy.special as spe
import matplotlib.colors as mcolors


# =========================================================
#                    PHYSICAL PARAMETERS
# =========================================================

lbd = 5e-11  # m
k = np.pi*2/lbd
sig = 1e-10  # m
m = 9.109e-31  # kg
L = 1e-8   # m
hbar = 1.05457182e-34  # kg.m²/s

# =========================================================
#                   INTEGRATION PARAMETERS
# =========================================================

# Define a user picked value of the mesh size
# Just make sure M is an integer as it's used for indexing
delta = 5e-12  # m
M = int(np.round(L/delta))  # Mdelta = L , #np.round before int to avoid floating-point precision truncature
epsilon = 1e-19  # s

tf = 8e-16  # s

# Time to plot
t_plot = np.array([0, 2e-16, 4e-16, 6e-16, 8e-16]) 

# Space array
# Up to M elements, WE GET RID OF THE ENDPOINT DUE TO PERIODICBOUNDARY CONDITION
x = np.linspace(-L/2, L/2, M, endpoint=False)
# Ensure we have M points (instead of M+1 as usual cause we got rid of the last one due to BC)
# print(len(x), M)

# Alpha cste as an ease of writing
alpha = 1j*epsilon*hbar/(4*m*delta**2)


# =========================================================
#                    FUNCTIONS DEFINITIONS
# =========================================================

# Wavefunction at t = 0
def psi_ini(x):
    return 1/(np.pi**(1/4)*np.sqrt(sig))*np.exp(-x**2/(2*sig**2))*np.exp(1j*k*x)

def compute_B(psi_arr):
    return psi_arr*(1-2*alpha) + alpha*(np.roll(psi_arr,1) + np.roll(psi_arr,-1))


# =========================================================
#                FUNCTIONS CALLS & PRINTS
# =========================================================

# Compute psi psi(x, 0)
psi_ini_arr = psi_ini(x)
# Use it to build initial B vec
B = compute_B(psi_ini_arr)

# Useful check to ensure the starting array is not all zeroes, since we can't check 2000 rows by hand
'''print(B)
print(np.any(B))
'''

# Building A
identity = np.identity(len(psi_ini_arr), dtype=float)  # I
diag = (1+2*alpha)*identity   # Diag part of A
upper_diag = -alpha*np.roll(identity, shift=-1, axis=0)  # Shift -1 push every column up
lower_diag = -alpha*np.roll(identity, shift=1, axis=0)  # Shift 1 push every column down
A = diag + upper_diag + lower_diag

# Compute A⁻1, since running linalg.solve for such a huge matrix and that much iterations will take forever, instead we can juste rewrite the system as A-1 @ B = PSI^n+1 knowing A 
A_inv = np.linalg.inv(A)
# psi vector that will be computed
psi = np.copy(psi_ini_arr)

# Steps counter to identify cleanly proper t to plot
steps = int(np.round(tf/epsilon))
true_tf = steps*epsilon # True final time in 'timesteps'
# Get at which steps do we have to plot
steps_plot = np.round(t_plot/epsilon).astype(np.int_)


# =========================================================
#             FINAL ITERATION LOOP AND PLOT
# =========================================================

fig, ax = plt.subplots()

for n in range(steps+1):

    if n in steps_plot:
        _ = ax.plot(x, psi.real, '-', label=rf't = {n*epsilon} s')

    psi = A_inv @ B  # get psi^n+1
    B = compute_B(psi) # recompute B from psi^n+1

ax.set_xlabel(r'$x$ (m)')
ax.set_ylabel(r'$Re(\Psi)$')
ax.set_title('Evolution of the wavefunction over time')
plt.legend()
plt.grid()
plt.show()

