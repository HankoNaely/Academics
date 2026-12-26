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

R = 6371 # km

# =========================================================
#                      GIVEN DATA  
# =========================================================

cities = ['Paris', 'Lyon', 'Toulouse', 'Nice', 'Nantes', 'Montpellier', 'Strasbourg',
'Bordeaux', 'Lille', 'Le Havre', 'Clermont-Ferrand', 'Limoges', 'Orleans']
longitudes = [2. + 21./60. + 7./3600., 4. + 49./60. + 56./3600., 1. + 26./60. + 38./3600.,
7. + 16./60. + 17./3600., - (1. + 33./60. + 10./3600.), 3. + 52./60. + 38./3600.,
7. + 45./60. + 8./3600., - (0. + 34./60. + 46./3600.), 3. + 3./60. + 48./3600.,
0. + 6./60., 3. + 4./60. + 56/3600., 1. + 15./60., 1. + 54./60. + 32./3600.]
latitudes = [48. + 51./60. + 24./3600., 45. + 45./60. + 28./3600., 43. + 36./60. + 16./3600.,
43. + 41./60. + 45/3600., 47. + 13./60. + 5./3600., 43. + 36./60. + 43./3600.,
48. + 34./60. + 24./3600., 44. + 50./60. + 16./3600., 50. + 38./60. + 14./3600.,
49. + 29./60. + 24./3600., 45. + 46./60. + 33./3600., 45. + 51./60.,
47. + 54./60. + 9./3600.]

# Turn tuples into Numpy array because else I'm pretty sure my teacher is gonna kill me
cities_arr = np.array(cities)
longitudes_arr = np.radians(longitudes)
latitudes_arr = np.radians(latitudes)

# =========================================================
#                  FUNCTIONS DEFINITION
# =========================================================

def compute_distance(lbd1, lbd2, phi1, phi2):
    return np.round(R * np.arccos(np.cos(phi1)*np.cos(phi2)*np.cos(lbd1-lbd2) + np.sin(phi1)*np.sin(phi2)),1)

def path_distance(city_rank, distances):
    # Just ease of writing
    d = distances
    # Null variable to add the distance during the loop
    L = 0
    # -1 because there is no distance between the last city of the path and something else
    for n in range(len(city_rank)-1):
        L += d[city_rank[n], city_rank[n+1]]
    # Finally add the return to Paris
    L += d[city_rank[-1],0]

    return L

def simulated_annealing(distances, alpha, Ti, Tf):
    
    d = distances
    T = Ti

    # Initial path
    path_ini = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

    while T > Tf:

        path_trial = np.copy(path_ini)

        # Roll the two cities to swap :
        i = random.randint(1, len(path_ini)-1)
        j = random.randint(1, len(path_ini)-1)

        # Swap them
        path_trial[i], path_trial[j] = path_trial[j], path_trial[i]

        # Compute respective lengths
        ini_length = path_distance(path_ini, d)
        trial_length = path_distance(path_trial, d)

        if trial_length < ini_length: # Equivalent to Pnew > Pold since length are positives
            path_ini[:] = path_trial
        else:
            r = random.random()
            if np.exp((ini_length - trial_length)/T) > r:
                path_ini[:] = path_trial

        # Update T to decrease it
        T = T * (1 - alpha)

    return path_ini


# Build the nxn matric of distances
d = np.empty((len(cities_arr), len(cities_arr)))

for i in range(np.shape(d)[0]):
    for j in range(np.shape(d)[1]):
        d[i,j] = compute_distance(longitudes_arr[i], longitudes_arr[j], latitudes_arr[i], latitudes_arr[j])

# The predicted shortest path
shortest_path = np.array([0, 12, 11, 10, 1, 3, 5, 2, 7, 4, 9, 8, 6])
shortest_length = path_distance(shortest_path, d)

# =========================================================
#                FUNCTIONS CALLS & PRINTS
# =========================================================

# Arrays of alphas to compute for
alpha_arr = np.logspace(-4, -1, 4)
# Arrays of L, one for each alpha, to fill
L_arr = np.empty(len(alpha_arr))

for i in range(len(alpha_arr)):
    # Initialize L value, we'll add each new L estimation to it and then divide to get the mean
    L = 0
    for n in range(20):
        path = simulated_annealing(d, alpha_arr[i], Ti=100, Tf=1e-5)
        L += path_distance(path, d)
    L_arr[i] = L/20 


# =========================================================
#                    PLOTTING GRAPHS
# =========================================================

# Log (abcisse only) plot of average L for each alpha (Question 5)
fig, ax = plt.subplots()
log_L_alpha_graph = ax.semilogx(alpha_arr, L_arr, '-', marker='.')
ax.set_xlabel(r'$\alpha$')
ax.set_ylabel(r'$\langle L \rangle$')
ax.set_title('Average length of the path as a function of alpha')
plt.grid()
plt.show()

# Log (abcisse only) plot of average L for each alpha (Question 6)
fig, ax = plt.subplots()
L_Lmin_graph = ax.loglog(alpha_arr, L_arr - shortest_length, '-', marker='.')
ax.set_xlabel(r'$\alpha$')
ax.set_ylabel(r'$\langle L \rangle - L_{\text{min}}$')
ax.set_title('Delta to the shortest path as a function of alpha')
plt.grid()
plt.show()