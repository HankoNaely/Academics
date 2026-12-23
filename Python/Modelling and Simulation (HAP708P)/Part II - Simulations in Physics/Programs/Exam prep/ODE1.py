import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from scipy.integrate import solve_ivp

t = np.linspace(0, 1, 100)

# =========================================================
#                     FUNCTIONS DEFINITIONS
# =========================================================
def exact_solution(t):
    return np.tan(t**2/2 + np.pi/4)

def derivative_ode(t,x):
    return t*(x**2 + 1)

def euler(h, xi=1., ti=0., tf=1.):
    # Pre-constructed arrays t and x
    t_arr = np.arange(ti, tf+h, h) 
    x_arr = np.copy(t_arr)

    # Initial values
    x_arr[0] = xi
    t_arr[0] = ti

    for i in range(1, len(t_arr)):
        # Update x and t to fill the pre-constructed arrays
        x_arr[i] = x_arr[i-1] + h*derivative_ode(t_arr[i-1],x_arr[i-1])

        # t_arr[i] = t_arr[i-1] + h  
        # /!\ Usless computation since t array is precomputed beforehand !

    return t_arr, x_arr

def rel_global_err(x_exact, x_arr, t_arr):
    # Get the last time value of the array to make sure we compare both functions at the exact same value
    t = t_arr[-1]
    #print(f'Visual check that {t} = 1.0')
    return np.abs((x_exact(t) - x_arr[-1])/x_exact(t))

def rk4(h, xi=1., ti=0., tf=1.):
    # Pre-constructed arrays t and x
    t_arr = np.arange(ti, tf+h, h) 
    x_arr = np.copy(t_arr)

    # Initial values
    x_arr[0] = xi
    t_arr[0] = ti

    for i in range(1, len(t_arr)):
        # Update x and t to fill the pre-constructed arrays using RK4
        k1 = h*derivative_ode(t_arr[i-1], x_arr[i-1])
        k2 = h*derivative_ode(t_arr[i-1] + h/2, x_arr[i-1] + k1/2)
        k3 = h*derivative_ode(t_arr[i-1] + h/2, x_arr[i-1] + k2/2)
        k4 = h*derivative_ode(t_arr[i-1] + h, x_arr[i-1] + k3)
        
        x_arr[i] = x_arr[i-1] + (1/6)*(k1 + 2*k2 + 2*k3 + k4)

        # t_arr[i] = t_arr[i-1] + h  
        # /!\ Usless computation since t array is precomputed beforehand !

    return t_arr, x_arr

def compute_epsilon(x, n=13):
    # Used to plot h values from 10^-5 to 10⁻1
    log = np.logspace(-5, -1, n)
    epsilons = np.empty_like(log)

    for i, h in np.ndenumerate(log):
        t_harr, x_harr = x(h)
        epsilons[i] = rel_global_err(exact_solution, x_harr, t_harr)

    # Extract the slope to check the order p
    slope, *_ = linregress(np.log(log), np.log(epsilons))

    return epsilons, log, slope

def python_solver(xi=1., ti=0., tf=1.):
    # solve_ivp accepts only arrays as initial condition
    ini = np.array([xi])
    sol = solve_ivp(derivative_ode, [ti, tf], ini, method='DOP853', atol=1e-15, rtol=1e-13)

    return sol.t, sol.y[0]

def heun(h, xi=1., ti=0., tf=1.):
    # Pre-constructed arrays t and x
    t_arr = np.arange(ti, tf+h, h) 
    x_arr = np.copy(t_arr)

    # Initial values
    x_arr[0] = xi
    t_arr[0] = ti

    for i in range(1, len(t_arr)):
        # Update x and t to fill the pre-constructed arrays
        # Course's algorithm reference :
        # t' => t[i-1]
        # t => t[i]
        # x => x[i-1]

        y = x_arr[i-1] + h*derivative_ode(t_arr[i-1],x_arr[i-1])
        x_arr[i] = x_arr[i-1] + 0.5*h*derivative_ode(t_arr[i-1],x_arr[i-1]) + 0.5*h*derivative_ode(t_arr[i], y)

    return t_arr, x_arr

# =========================================================
#                     FUNCTIONS CALLS & PRINTS
# =========================================================

# ODE resolutions (Question 5, 10 and 13)
t_arr, x_arr = euler(0.01)
t_rk_arr, x_rk_arr = rk4(0.01)
t_rk8_arr, x_rk8_arr = python_solver()

# Single epsilon computation (Question 6 and 15)
err = rel_global_err(exact_solution, x_arr, t_arr)
print(f'Relative global error at the end of the integration is {err*100:.2f}% (Euler)')

rk8_err = rel_global_err(exact_solution, x_rk8_arr, t_rk8_arr)
print(f'Relative global error at the end of the integration is {rk8_err*100:.5f}% (RK8, solve_ivp)')

# Epsilons computations (Question 7, 11 and 17)
euler_epsilons, euler_log, euler_slope = compute_epsilon(euler)
print(f'Euler method is of order p = {euler_slope:.2f} according to fit')
rk4_epsilons, rk4_log, rk4_slope = compute_epsilon(rk4)
print(f'RK4 method is of order p = {rk4_slope:.2f} according to fit')
heun_epsilons, heun_log, heun_slope = compute_epsilon(heun)
print(f'Heun method is of order p = {heun_slope:.2f} according to fit')

# =========================================================
#                     PLOTTING GRAPHS
# =========================================================
# Question 5
fig, ax = plt.subplots()
ex_sol_graph = ax.plot(t, exact_solution(t), '-', label='Exact solution')
euler_sol_graph = ax.plot(t_arr, x_arr, '+', color='g', label='Forward Euler')
ax.set_xlabel(r'$t$')
ax.set_ylabel(r'$x(t)$')
ax.set_title('Comparative plot of the exact solution of x(t) and the Euler Forward approximation')
plt.legend()
plt.grid()
plt.show()

# Question 7
fig, ax = plt.subplots()
epsilons_h_graph = ax.loglog(euler_log, euler_epsilons, '+', color='red')
order_1_ref = ax.loglog(euler_log, euler_log, '-', label='p = 1 (reference)')
ax.set_xlabel(r'$h$')
ax.set_ylabel(r'$\epsilon(h)$')
ax.set_title('Variation of the relative global error as a function of the timestep h (Euler Fwd.)')
plt.legend()
plt.grid()
plt.show()

# Question 10
fig, ax = plt.subplots()
ex_sol_graph = ax.plot(t, exact_solution(t), '-', label='Exact solution')
euler_sol_graph = ax.plot(t_arr, x_arr, '+', color='g', label='Forward Euler')
rk4_sol_graph = ax.plot(t_rk_arr, x_rk_arr, '+', color='r', label='RK4')
ax.set_xlabel(r'$t$')
ax.set_ylabel(r'$x(t)$')
ax.set_title('Comparative plot of the exact solution of x(t), Euler Forward and RK4 methods')
plt.legend()
plt.grid()
plt.show()

# Question 11
fig, ax = plt.subplots()
epsilons_h_rk_graph = ax.loglog(rk4_log, rk4_epsilons, '+', color='red')
order_4_ref = ax.loglog(rk4_log, rk4_log**4, '-', label='p = 4 (reference)')
ax.set_xlabel(r'$h$')
ax.set_ylabel(r'$\epsilon(h)$')
ax.set_title('Variation of the relative global error as a function of the timestep h (RK4)')
plt.legend()
plt.grid()
plt.show()

# Question 13
fig, ax = plt.subplots()
ex_sol_graph = ax.plot(t, exact_solution(t), '-', label='Exact solution')
rk8_sol_graph = ax.plot(t_rk8_arr, x_rk8_arr, '+', color='r', label='RK8')
ax.set_xlabel(r'$t$')
ax.set_ylabel(r'$x(t)$')
ax.set_title('Comparative plot of the exact solution of x(t) and RK8 method')
plt.legend()
plt.grid()
plt.show()

# Question 14
# solve_ivp makes use of an dynamic adaptative timestep value, it dynamically changes h based on how fast the function is varying and the target tolerance

# Question 17
fig, ax = plt.subplots()
epsilons_h_heun_graph = ax.loglog(heun_log, heun_epsilons, '+', color='red')
order_2_ref = ax.loglog(heun_log, heun_log**2, '-', label='p = 2 (reference)')
ax.set_xlabel(r'$h$')
ax.set_ylabel(r'$\epsilon(h)$')
ax.set_title('Variation of the relative global error as a function of the timestep h (Heun)')
plt.legend()
plt.grid()
plt.show()