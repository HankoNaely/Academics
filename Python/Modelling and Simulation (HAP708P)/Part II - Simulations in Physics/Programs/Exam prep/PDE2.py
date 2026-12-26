import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from scipy.integrate import solve_ivp
import scipy.special as spe
import matplotlib.colors as mcolors
import time


# =========================================================
#                   INTEGRATION PARAMETERS
# =========================================================
# Define a user picked value of the mesh size, common to both x and y
# Just make sure M is an integer as it used for indexing
delta = 0.01
M = int(np.round(1/delta))

# Stops the iteration when the maximum difference between n and n+1 is <= 1e-3
stop_crit = 1e-6

# =========================================================
#                    FUNCTIONS DEFINITIONS
# =========================================================

# FTCS_step with added difference computation for convergence
def FTCS_step(V):

    V_new = np.copy(V)

    # V array where every position i is shifted to i+1
    frwd_y_roll = np.roll(V, shift=1, axis=0)     # k+1
    brwd_y_roll = np.roll(V, shift=-1, axis=0)     # k-1

    frwd_x_roll = np.roll(V, shift=1, axis=1)   # j+1
    brwd_x_roll = np.roll(V, shift=-1, axis=1)   # j-1

    # Set the new V
    V_new[1:-1,1:-1] = (1/4) * (frwd_x_roll[1:-1,1:-1] + brwd_x_roll[1:-1,1:-1] + frwd_y_roll[1:-1,1:-1] + brwd_y_roll[1:-1,1:-1])

    # Added the difference computation for convergence
    diff = np.sum(np.abs(V-V_new)) / np.sum(np.abs(V))

    # Update the old V
    V[:] = V_new

    return diff

def total_iteration(stop_crit, func):

    # we should go from 0 to M, so M+1 elements
    V = np.zeros((M+1, M+1), dtype=float)
    # Fill the top bar with the fixed 1V potential
    V[0,:] = 1

    diff = np.inf

    # Keeping track of the time/iterations for comparison later on
    counter = 0
    t_start = time.perf_counter()

    while diff >= stop_crit:

        diff = func(V)
        counter += 1

    elapsed = time.perf_counter() - t_start
    print(f"Done, converged in {counter} iterations ({round(elapsed,3)} s)!")

    return V, elapsed, counter

def gauss_seidel(V):

    V_prev = np.copy(V)

    for l in range(1, np.shape(V)[0]-1):
        for c in range(1, np.shape(V)[1]-1):
            V[l, c] = (1/4) * (V[l+1, c] + V[l-1, c] + V[l, c+1] + V[l, c-1])

    # Added the difference computation for convergence
    diff = np.sum(np.abs(V_prev-V)) / np.sum(np.abs(V_prev))

    return diff

def overrelaxation(V, w=1.94):

    V_prev = np.copy(V)

    # Gauss-Seidel part
    for l in range(1, np.shape(V)[0]-1):
        for c in range(1, np.shape(V)[1]-1):
            # Edited Gauss-Seidel with overrelaxation weights
            V[l, c] = w * (1/4) * (V[l+1, c] + V[l-1, c] + V[l, c+1] + V[l, c-1]) + (1-w) * V[l, c]

    diff = np.sum(np.abs(V_prev-V)) / np.sum(np.abs(V_prev))

    return diff

def exact_sol():

     # we should go from 0 to M, so M+1 elements
    x = np.linspace(0., 1., M+1)
    y = np.linspace(1., 0., M+1) # Careful here, we have to invert y since we placed the V = 1 at the top row (line 0)

    # Return two arrays of coordinate to compute 2D function
    X, Y = np.meshgrid(x, y)

    # Empty array to fill with the values
    V = np.zeros_like(X)

    for m in range(100):
        V += (4/np.pi) * ( np.sin((2*m + 1)*np.pi*X) * np.sinh((2*m +1)*np.pi*Y) ) / ((2*m + 1)* np.sinh((2*m+1)*np.pi))

    return V

def relative_err(V_m, V_ex):
    return np.sum(np.abs(V_m - V_ex))/np.sum(np.abs(V_ex))

# =========================================================
#                FUNCTIONS CALLS & PRINTS
# =========================================================

# Exact solution (Question 5)
V_ex = exact_sol()

# Solving using Jacobi, and computing relative error (Question 2,3 and 5)
print(f'Jacobi:')
V_jacobi, elapsed_jacobi, counter_jacobi = total_iteration(stop_crit, FTCS_step)
err_jacobi = relative_err(V_jacobi, V_ex)
print(f'Relative error = {err_jacobi*100:.2f}%')

print(f'Gauss-Seidel:')
V_gauss, elapsed_gauss, counter_gauss = total_iteration(stop_crit, gauss_seidel)
err_gauss = relative_err(V_gauss, V_ex)
print(f'Relative error = {err_gauss*100:.2f}%')

print(f'Overrelaxation:')
V_overr, elapsed_overr, counter_oveerr = total_iteration(stop_crit, overrelaxation)
err_overr = relative_err(V_overr, V_ex)
print(f'Relative error = {err_overr*100:.2f}%')


# =========================================================
#                    PLOTTING GRAPHS
# =========================================================

# Exact solution (not required, but visual check to ensure the exact solution consistency) (Question 5)
plt.imshow(V_ex, origin="upper", extent=[0, 1, 0, 1], cmap="inferno")
plt.colorbar(label=r"$\phi$ (V)")
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Electrostatic potential (Exact solution)")
plt.show()


# Solving using Jacobi (Question 2)
plt.imshow(V_jacobi, origin="upper", extent=[0, 1, 0, 1], cmap="inferno")
plt.colorbar(label=r"$\phi$ (V)")
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Electrostatic potential (Jacobi method)")
plt.show()

# Solving using Guess-Seindel (Question 3)
plt.imshow(V_gauss, origin="upper", extent=[0, 1, 0, 1], cmap="inferno")
plt.colorbar(label=r"$\phi$ (V)")
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Electrostatic potential (Gauss-Seidel method)")
plt.show()

# Solving using Overrelaxation (Question 4)
plt.imshow(V_overr, origin="upper", extent=[0, 1, 0, 1], cmap="inferno")
plt.colorbar(label=r"$\phi$ (V)")
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Electrostatic potential (Overrelaxation method)")
plt.show()
