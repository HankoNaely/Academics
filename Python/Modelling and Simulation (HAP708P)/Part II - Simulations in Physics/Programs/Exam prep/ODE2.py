import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from scipy.integrate import solve_ivp
import scipy.special as spe

x = np.linspace(-2, 2, 100)
t = np.linspace(0, 10, 100)
h = 0.02

# =========================================================
#                     FUNCTIONS DEFINITIONS
# =========================================================

def potential(x):
    return (10/4)*(x-1)**2*(x+1)**2

def force(x):
    return 10*x*(1 - x**2)

def derivative(z):
    # Takes in ([x,p]) and return ([p, F])
    x, p = z[0], z[1]
    f = force(x)

    return np.array([p,f])
 
def rk4(h, xi=0., pi=-1., ti=0., tf=10.):
    # Pre-constructed arrays t and (x, p)
    t_arr = np.arange(ti, tf+h, h) 
    x_p_arr = np.empty((len(t_arr), 2))

    # Initial values (col 0 = x, col 1 = p, line = t)
    x_p_arr[0,:] = xi, pi
    t_arr[0] = ti

    for i in range(1, len(t_arr)):
        # Previous Z vector ([x(t=i-1), p(t=i-1)]) 
        # We vectorized the problem, plugging (x, p) as a vector Z and solver for the derivative of Z = (p, F) instead of doing one derivative and k computation per function.
        # Had f(Z) been a function of t, we would simply add it as a variable in the derivative(z) and call it with the half time steps h/2 during k computations.
        zi_prev = x_p_arr[i-1,:]

        k1 = h*derivative(zi_prev)
        k2 = h*derivative(zi_prev + k1/2)
        k3 = h*derivative(zi_prev + k2/2)
        k4 = h*derivative(zi_prev + k3)
  
        # Updated Z vector
        x_p_arr[i,:] = zi_prev + (1/6)*(k1 + 2*k2 + 2*k3 + k4)

    # Return t, x, p
    return t_arr, x_p_arr[:,0], x_p_arr[:,1]

def verlet(h, xi=0., pi=-1., ti=0., tf=10.):
   # Pre-constructed arrays t and (x, p)
    t_arr = np.arange(ti, tf+h, h) 
    x_p_arr = np.empty((len(t_arr), 2))

    # Initial values (col 0 = x, col 1 = p, line = t)
    x_p_arr[0,:] = xi, pi
    t_arr[0] = ti

    # Verlet algorithm reference to course :
    # x = x
    # p = v (= x')
    # force(x) = a (= x'')

    for i in range(1, len(t_arr)):
        # Just a quick optimization so that I don't compute f_prev twice
        f_prev = force(x_p_arr[i-1,0])

        x_p_arr[i,0] = x_p_arr[i-1,0] + h*x_p_arr[i-1,1] + (h**2/2)*f_prev
        x_p_arr[i,1] = x_p_arr[i-1,1] + (h/2)*(f_prev + force(x_p_arr[i,0]))

    return t_arr, x_p_arr[:,0], x_p_arr[:,1]

def exact_sol(t):
    period = 2*(2./15.)**0.25*spe.ellipk(1./(12. - 2.*np.sqrt(30.)))
    n = np.floor(t/period)
    tred = t - n * period

    return np.sign(tred - period/2.)*np.sqrt((np.sqrt(6./5.)-1.)*(1./spe.ellipj(120**(1./4.)*tred, 0.5+np.sqrt(30.)/12)[2]**2-1.))

# =========================================================
#                     FUNCTIONS CALLS & PRINTS
# =========================================================

# ODE resolutions (Question 4)
t_arr_rk4, x_arr_rk4, p_arr_rk4 = rk4(h)
t_arr_ver, x_arr_ver, p_arr_ver = verlet(h)

# =========================================================
#                     PLOTTING GRAPHS
# =========================================================

# Question 2
fig, ax = plt.subplots()
pot_energy_graph = ax.plot(x, potential(x), '-')
ax.set_xlabel(r'$x$')
ax.set_ylabel(r'$V(x)$')
ax.set_title('Potential energy as a function of x')
plt.grid()
plt.show()

# Question 4
fig, ax = plt.subplots()
pos_time_rk4_graph = ax.plot(t_arr_rk4, x_arr_rk4, '.-', label='RK4')
pos_time_verlet_graph = ax.plot(t_arr_ver, x_arr_ver, '--', label='Verlet')
pos_time_exact_graph = ax.plot(t, exact_sol(t), '-', label='Exact sol.')
ax.set_xlabel(r'$t$')
ax.set_ylabel(r'$x(t)$')
ax.set_title('Position of the material point as a function of time (Comparison betwween methods)')
plt.legend()
plt.grid()
plt.show()
