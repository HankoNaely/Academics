import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from scipy.integrate import solve_ivp
import scipy.special as spe
import matplotlib.colors as mcolors
import time
import random
from scipy import constants

# =========================================================
#                  PHYSICAL PARAMETERS
# =========================================================

T = 20 # K
# Amount of atoms
N = 1000

# Steps
M = 200000
# Array of steps for the plot E(steps)
steps_arr = np.arange(0, M+1)
# Initial energy with everyone at fundamental 
E_ini = (0.5*np.pi**2)*3*N

# =========================================================
#                  FUNCTIONS DEFINITION
# =========================================================

def MC_step(n_arr, E, T):

    # Picks the atom
    i = random.randint(0, N-1)
    # Picks one of its quantum number
    n = random.randint(0, 2)
    # Picks the sign randomly
    s = random.choice([-1, 1])
    # s = 2 * np.random.randint(0, 2) - 1 is a listless way to do a -1/1 roll
        
    # Only proceed if the new value is not 0
    if (n_arr[i, n] + s) != 0:
        delta_E = (0.5*np.pi**2)*(2*s*n_arr[i, n] + 1)

        if delta_E < 0: # Equivalent in this case to P_newE > P_oldE since we have positive energies
            # If the new probability is greater, this point is automatically accepted
            n_arr[i, n] += s
            return E + delta_E
        else:
            r = random.random()   # Between 0. and 1.0, for custom range use random.uniform(a, b)
            if np.exp(-delta_E/T) > r:  # Equivalent to P_new/P_old
                n_arr[i, n] += s
                return E + delta_E

    return E

def mean_energy(E_arr, Mb):
    # Cuts the burn-in phase of the array
    E_arr_cut = E_arr[Mb:]
    
    return np.mean(E_arr_cut)

def iterate_MC_step(M, N, E_ini, T, steps_arr):

    # Array storing quantum numbers of the whole system, all starting in ground states
    n_arr = np.ones((N, 3), dtype=int)
    # Array to fill with energies
    E_arr = np.zeros_like(steps_arr, dtype=float)
    E_arr[0] = E_ini

    # Compute
    for m in range(1, M+1):
        # Store this new iteration no matter what happend
        E_arr[m] = MC_step(n_arr, E_arr[m-1], T)

    return E_arr

# =========================================================
#                FUNCTIONS CALLS & PRINTS
# =========================================================

# Compute the chain for N = 1000, T = 10, M = 200000 (Question 3)
E_arr_Q3 = iterate_MC_step(M, N, E_ini, T, steps_arr)

# Set the parameters to compute the mean energy for each temperature (Question 4)
T_arr = np.arange(0, 22, 2)
E_mean = np.zeros_like(T_arr, dtype=float)
# Safe upperlimit of the burnin phase across T_arr range
Mb = 50000

for i in range(len(T_arr)):
    E_i = iterate_MC_step(M, N, E_ini, T_arr[i], steps_arr)
    E_mean[i] = mean_energy(E_i, Mb)


# =========================================================
#                    PLOTTING GRAPHS
# =========================================================

# Markov chain plot (Question 3)
fig, ax = plt.subplots()
energ_steps_graph = ax.plot(steps_arr, E_arr_Q3, '-')
ax.set_xlabel(r'Steps M')
ax.set_ylabel(r'$E$')
ax.set_title('Markov chain of energy')
plt.grid()
plt.show()

# Mean energy plot (Question 4)
fig, ax = plt.subplots()
E_mean_graph = ax.plot(T_arr, E_mean/N, '-', marker='.')
ax.set_xlabel(r'T' (K))
ax.set_ylabel(r'$\langle $E$ \rangle$ (eV)')
ax.set_title('Mean energy as a function of temperature')
plt.grid()
plt.show()
    
