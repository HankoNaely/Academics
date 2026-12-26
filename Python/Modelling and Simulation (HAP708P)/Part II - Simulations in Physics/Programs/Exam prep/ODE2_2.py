import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from scipy.integrate import solve_ivp
import scipy.special as spe
import matplotlib.colors as mcolors

# Why do we HAVE to recast into a vectorized system ?
# Verlet can't work, because of the dissipation term (function of velocities, not only position) energy won't be conserved !
# Standard methods like RK4 works only on first-order ODE

h = 0.01

# Physical cste
alpha = (1.21*np.pi*(10.16e-2)**2*0.47)/(2*4.08)
g = 9.81

# =========================================================
#                     FUNCTIONS DEFINITIONS
# =========================================================

def derivative(z):
    # Takes z and returns f(z)

    x, y, vx, vy = z[0], z[1], z[2], z[3]

    f1 = vx
    f2 = vy
    f3 = -alpha*vx*np.sqrt(vx**2 + vy**2)
    f4 = -g -alpha*vy*np.sqrt(vx**2 + vy**2)

    return np.array([f1,f2,f3,f4])
 
def rk4(h, vi, thetai, xi=0., yi=0., ti=0.):

    # vi components from the angle
    vxi = vi*np.cos(np.radians(thetai))
    vyi = vi*np.sin(np.radians(thetai))

    # Estimated tf from dragless model (CONSIDERING yi = 0)
    tf = 2*vyi/g

    # Pre-constructed arrays t and (x, y, vx, vy)
    # MUST ESTIMATE TF FIRST
    t_arr = np.arange(ti, tf+h, h) 
    xvx_yvy_arr = np.empty((len(t_arr), 4))

    # Initial values
    xvx_yvy_arr[0,:] = xi, yi, vxi, vyi

    for i in range(1, len(t_arr)):

        # Previous Z vector
        zi_prev = xvx_yvy_arr[i-1,:]

        k1 = h*derivative(zi_prev)
        k2 = h*derivative(zi_prev + k1/2)
        k3 = h*derivative(zi_prev + k2/2)
        k4 = h*derivative(zi_prev + k3)
  
        # Updated Z vector
        xvx_yvy_arr[i,:] = zi_prev + (1/6)*(k1 + 2*k2 + 2*k3 + k4)

        # Break when the ball hits the ground
        if xvx_yvy_arr[i,1] <= 0.:
            return t_arr[:i], xvx_yvy_arr[:i,0], xvx_yvy_arr[:i,1], xvx_yvy_arr[:i,2], xvx_yvy_arr[:i,3]
        else:
            continue

    # Return t, x, y, vx, vy
    return t_arr, xvx_yvy_arr[:,0], xvx_yvy_arr[:,1], xvx_yvy_arr[:,2], xvx_yvy_arr[:,3]

def get_y_at_target(x_target, h, vi, thetai):
    t_arr, x_arr, y_arr, _, _ = rk4(h, vi, thetai)
    if x_arr[-1] < x_target:
        trial_y = -1.0 # Hit the ground before reaching x = 1000m
    else:
        # Use interp in case the slope is so steep it misses target due to discretization of the (y,x) pairs
        trial_y = np.interp(x_target, x_arr, y_arr)
    return trial_y

# =========================================================
#                     FUNCTIONS CALLS & PRINTS
# =========================================================

# Root-finding bissection (Question 4)
# Target height
target_y = 15
# Tolerance (in meters here)
epsilon = 0.10
# Range of the initial guess (theta)
theta_min = np.array([0., 50.])
theta_max = np.array([10., 60.])
# Will be filled by the loop
trial_theta = np.zeros(2)
trial_y = np.zeros(2)

# Compute for both windows
for i in range(len(theta_min)):
    # Value to test first
    trial_theta[i] = (theta_min[i] + theta_max[i])/2

    # Get the actual y value at target
    trial_y[i] = get_y_at_target(x_target=1000, h=h, vi=700, thetai=trial_theta[i])

    # Value at theta_min: positive if theta_min shoots ABOVE target, negative if BELOW, will be used to guide wether to increase or decrease theta
    y_at_min = get_y_at_target(x_target=1000, h=h, vi=700, thetai=theta_min[i])
    f_min = y_at_min - target_y

    while np.abs(trial_y[i] - target_y) > 0.10:
        # Making sure the loop is looking in the proper direction, sometimes the upper bound may in fact be the lower depending on the trajectory
        f_trial = trial_y[i] - target_y

        if f_min * f_trial > 0:     # trial_y is on the SAME side of target_y as theta_min
            theta_min[i] = trial_theta[i]
            f_min = f_trial
        else:                       # trial_y is on the OPPOSITE side of target_y from theta_min
            theta_max[i] = trial_theta[i]

        trial_theta[i] = (theta_min[i] + theta_max[i])/2

        # Recompute with new bounds
        trial_y[i] = get_y_at_target(x_target=1000, h=h, vi=700, thetai=trial_theta[i])

# Kinetic energy computation (Question 4 c.)
# Same height, so same Ep, we only compare speed
v = np.zeros(len(trial_theta))
for i in range(len(trial_theta)):
    _, x_arr, _, vx_arr, vy_arr = rk4(h, vi=700, thetai=trial_theta[i])
    vx = np.interp(1000, x_arr, vx_arr)
    vy = np.interp(1000, x_arr, vy_arr)
    v[i] = vx**2 + vy**2

print(trial_theta)
print(v)



# =========================================================
#                     PLOTTING GRAPHS
# =========================================================

# Question 3
fig, ax = plt.subplots()

for thetai in range(10,90,10):
    t_arr_rk4, x_arr_rk4, y_arr_rk4, _, _ = rk4(h, vi=700, thetai=thetai)
    _ = ax.plot(x_arr_rk4, y_arr_rk4, '-', label=rf'$\theta_i$ = {thetai}')

ax.axhline(y=15, color='red', linestyle='--', linewidth=1.5, label='y = 15m')
ax.set_xlabel(r'$x(t)$')
ax.set_ylabel(r'$y(t)$')
ax.set_title('Trajectory of the cannonball over time for different starting angles')
plt.legend()
plt.grid()
plt.show()

# Question 4
fig, ax = plt.subplots()

for t in trial_theta:
    t_arr_rk4, x_arr_rk4, y_arr_rk4, _, _ = rk4(h, vi=700, thetai=t)
    _ = ax.plot(x_arr_rk4, y_arr_rk4, '-', label=rf'$\theta_i$ = {t:.1f}°')

ax.axhline(y=15, color='red', linestyle='--', linewidth=1.5, label='y = 15m')
ax.set_xlabel(r'$x(t)$')
ax.set_ylabel(r'$y(t)$')
ax.set_title('Trajectory of the cannonball that hits the target')
plt.legend()
plt.grid()
plt.show()

