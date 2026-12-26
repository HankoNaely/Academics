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

epsilon = 1.0 # define the range of the delta change

# Steps
M = 1000
# Array of steps for the plot S(steps)
steps_arr = np.arange(0, M+1)

# =========================================================
#                  FUNCTIONS DEFINITION
# =========================================================

def MC_sweep(theta, T, epsilon):

    # Sweep on each spin
    for i in range(len(theta)):
        
        # Random float number inbetween -epsilon and +epsilon
        delta = random.uniform(-epsilon,epsilon)

        delta_E = (2/len(theta)) * np.sin(delta/2) * (np.sum(np.sin(theta[i] - theta + (delta/2))) - np.sin(delta/2))

        if np.exp(-delta_E/T) > 1: # Equivalent in this case to P_newE > P_oldE
            # If the new probability is greater, this point is automatically accepted
            theta[i] += delta
        else:
            r = random.random()   # Between 0. and 1.0, for custom range use random.uniform(a, b)
            if np.exp(-delta_E/T) > r:  # Equivalent to P_new/P_old
                theta[i] += delta
    
    # Computation of the squared term in S that we will have to average
    # Sticks columns together
    vectors = np.column_stack((np.cos(theta), np.sin(theta)))
    intermediate_value = (1/len(theta))*np.sum(vectors, axis=0)
    value_to_average = intermediate_value[0]**2 + intermediate_value[1]**2

    return value_to_average

def iterate_MC_step(M, T, epsilon, steps_arr, N):

    # Empty array to fill with the squared term to average later
    v_to_avg = np.zeros_like(steps_arr, dtype=float)

    # Array of every spin theta
    theta_arr = np.zeros(N, dtype=float)

    # Compute
    for m in range(1, M+1):
        v_to_avg[m] = MC_sweep(theta_arr, T, epsilon)

    return v_to_avg

# =========================================================
#                FUNCTIONS CALLS & PRINTS
# =========================================================

# Computation across different temperature and different N, epsilon = 1.0
T_arr = np.linspace(0., 1., 12)
N_arr = np.array([20, 100, 200])

# Set by visually checking the following plot
Mb = 100
# Array with S list for every N*T pairing
S_list = np.empty((len(T_arr), len(N_arr)), dtype=float)

# This plot is just a visual check to get Mb values (burn-in phase)
fig, ax = plt.subplots()

for n in range(len(N_arr)):
    for i in range(len(T_arr)):
        v_to_avg = iterate_MC_step(M, T_arr[i], epsilon, steps_arr, N=N_arr[n])

        if n == 0:
            _ = ax.plot(steps_arr, v_to_avg, '--', label=f'T={T_arr[i]:.2f}, N={N_arr[n]}')   
        elif n == 1:
            _ = ax.plot(steps_arr, v_to_avg, '-', label=f'T={T_arr[i]:.2f}, N={N_arr[n]}')
        elif n ==2:
            _ = ax.plot(steps_arr, v_to_avg, '-.', label=f'T={T_arr[i]:.2f}, N={N_arr[n]}')    

        S_list[i, n] = np.sqrt(np.mean(v_to_avg[Mb:])) 

ax.set_xlabel(r'Steps M')
ax.set_ylabel(r'$S$')
ax.set_title('Markov chain')
plt.legend()
plt.grid()
plt.show()


# =========================================================
#                    PLOTTING GRAPHS
# =========================================================

# S(T) plot (Question 3)
fig, ax = plt.subplots()
for n in range(len(N_arr)):
    energ_steps_graph = ax.plot(T_arr, S_list[:,n], '-', marker='.', label=f'N={N_arr[n]}')
ax.set_xlabel(r'Temperature (K)')
ax.set_ylabel(r'$S$')
ax.set_title('Order parameter as a function of temperature for different N')
plt.legend()
plt.grid()
plt.show()

