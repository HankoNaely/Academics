import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from scipy.integrate import solve_ivp
import scipy.special as spe
import matplotlib.colors as mcolors


# =========================================================
#                    PHYSICAL PARAMETERS
# =========================================================

Ti = 800+273.15  # Initial temp in K
Ta = 20+273.15  # Air temperature in K

labd = 3    # Lambda in W/m/K
D = 1.6e-6   # D in m^2/s
R = 1  # R in m
alpha = 20  # Newton convection coefficient in W/m²/K
c = alpha*R/labd


# =========================================================
#                   INTEGRATION PARAMETERS
# =========================================================
# Define a user picked value of the mesh size
# Just make sure M is an integer as it used for indexing
delta = 0.01
M = int(np.round(1/delta))

# Define a target time (scd)
w_size = 120/14 # Size (in minutes) of a window
total_w = 14 # Total amount of windows
t = w_size*total_w*60

tau = D*t/R**2   # Dimensionless target time
theta_i = Ti - Ta   # Dimensionless intial temp

# Define hmax as safe limit regarding delta (von Neumann stability criterion, ~ delta²/2D where D is the dim of the problem)
# /!\ Careful, if it is not dimensionless, add to the denominateur the cste in front of the laplacien (here that would be diffusion coefficient D)
hmax = delta**2/10
# Compute N and h frrom h_max and the target time
N_per_w = int(np.ceil(tau/hmax)/total_w) # how many steps per w
N = N_per_w*total_w # total steps
h = tau / N
# This ensures with a given time limit we have stability and interger values of N consistent with our windowing


# Creating array for theta and space coordinates
# M+1 because 0 to M including both is M+1 steps, the 0th point + all from 1 to M, so M+1
theta = np.full(M+1, theta_i, dtype=float)
x = np.linspace(0., 1., M+1)

# =========================================================
#                    FUNCTIONS DEFINITIONS
# =========================================================

def FTCS_step(theta, x, c, delta, h):

    theta_new = np.copy(theta)

    # Ease of writings, just to not rewrite this for each term
    k = h/delta**2 
    x_plush = x + delta/2 #x_j+1/2
    x_minh = x - delta/2 # x_j-1/2

    # Theta array where every position i is shifted to i+1
    frwd_roll = np.roll(theta, 1)     # M => 0, 0 => 1
    brwd_roll = np.roll(theta, -1)     # M => M-1, 0 => -1

    # Set the new theta everywhere except for boundaries
    theta_new[1:-1] = theta[1:-1] + k / x[1:-1]**2 * (
      x_plush[1:-1]**2 * (brwd_roll[1:-1] - theta[1:-1])
    - x_minh[1:-1]**2  * (theta[1:-1] - frwd_roll[1:-1]))

    # New theta at j = 0
    theta_new[0] = theta[0] + 6*k*(theta[1] - theta[0])

    # New theta at j = M
    # Using the fact that x at M can be computed from x_plush and x_min already
    theta_new[-1] = theta[-1] + k * ((x_plush[-1]**2 + x_minh[-1]**2) * (theta[-2] - theta[-1]) - 2*c*delta*x_plush[-1]**2*theta[-1])

    theta[:] = theta_new

def FTCS_over_time(N, N_per_w, FTCS_step, theta, x, c, delta, h):

    # Question 3 b)
    fig, ax = plt.subplots()

    # For each timesteps in our window do:
    for steps in range(N+1):
        # Check if this is one of the time we gotta plot
        # If the amount of step is a multiple of a window size in steps
        if steps % N_per_w == 0:
            real_time = (steps*h*R**2/D)/60 # in minutes
            temp = theta + Ta
            _ = ax.plot(R*x, temp, '-', label=rf't = {real_time:.0f} min')

        # Update theta
        FTCS_step(theta, x, c, delta, h)
            
    ax.axhline(y=Ta, color='red', linestyle='--', label='Room temperature')
    ax.set_xlabel(r'$R$ (m)')
    ax.set_ylabel(r'$T(t,R)$ (K)')
    ax.set_title('Temperature of the sphere as a function of radius and time')
    plt.legend()
    plt.grid()
    plt.show()


# =========================================================
#                FUNCTIONS CALLS & PRINTS
# =========================================================

FTCS_over_time(N, N_per_w, FTCS_step, theta, x, c, delta, h)

    