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
#                  INTEGRATION PARAMETERS
# =========================================================

lower_bound = 0.
upper_bound = 1.

# Iteration per N to average
iteration = 20

# Logspace generate from 1^start to 1^stop
N_arr = np.logspace(2, 6, num=5, dtype=int)

# Shortcut, just for ease of writings
rng = np.random.default_rng()

# =========================================================
#                  FUNCTIONS DEFINITION
# =========================================================

def generate_x_uniform(N):
    # 1D array of N random floats, the uniform p(x) distribution
    return rng.uniform(lower_bound, upper_bound, size=N)
    
def p_uniform(x):
    # p(xi) itself is given by integrating it over 1-0, it's a cste p(xi) = c
    # so int_0^1 cdx = c(1-0) = 1 bcs of normalisation
    # so p(xi) = 1
    return 1

def I_montecarlo(x, p):
    return np.mean((1/p(x)) * (1/x**(1/3) + x/10))

def sampling_p(N):
    return generate_x_uniform(N)**1.5

def p_sampling(x):
    return 2/(3*x**(1/3))

# =========================================================
#                FUNCTIONS CALLS & PRINTS
# =========================================================

# Uniform computation (Question 2)
print('Using the uniform sampling:')

# I array to store the results for each N
I_arr = np.empty(5)

for n in range(len(N_arr)):
    I = 0
    for i in range(iteration):
        x_uniform = generate_x_uniform(N_arr[n])
        I += I_montecarlo(x_uniform, p_uniform)

    # Since we added the result of every iteration we divide by the total to get the average
    I_arr[n] = I/len(range(iteration))
    print(f'I = {I_arr[n]:.4f} for N = {N_arr[n]}')

# Sampled computation (Question 5)
print('Using the non-uniform sampling:')


# I array to store the results for each N
I_arr_s = np.empty(5)

for n in range(len(N_arr)):
    I = 0
    for i in range(iteration):
        x_uniform = sampling_p(N_arr[n])
        I += I_montecarlo(x_uniform, p_sampling)

    # Since we added the result of every iteration we divide by the total to get the average
    I_arr_s[n] = I/len(range(iteration))
    print(f'I = {I_arr_s[n]:.4f} for N = {N_arr[n]}')

# =========================================================
#                    PLOTTING GRAPHS
# =========================================================

# Loglog plot of the uniform distribution as a function of N (Question 2)
fig, ax = plt.subplots()
I_delta_N = ax.loglog(N_arr, np.abs(I_arr-(31/20)), '-', marker='.')
reference = ax.loglog(N_arr, N_arr**(-1/2), '--', color='red', label=r'Reference : $N^(-1/2)$')
ax.set_xlabel(r'$N$')
ax.set_ylabel(r'$|I - 31/20|$')
ax.set_title('Difference to exact solution of Monte Carlo integration as a function of N')
plt.grid()
plt.show()

# Loglog plot of the non-uniform distribution as a function of N (Question 5)
fig, ax = plt.subplots()
I_delta_N = ax.loglog(N_arr, np.abs(I_arr_s-(31/20)), '-', marker='.')
reference = ax.loglog(N_arr, N_arr**(-2/3), '--', color='red', label=r'Reference : $N^(-1/2)$')
ax.set_xlabel(r'$N$')
ax.set_ylabel(r'$|I - 31/20|$')
ax.set_title('Difference to exact solution of Monte Carlo integration as a function of N')
plt.grid()
plt.show()
    


