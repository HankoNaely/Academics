import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from scipy.integrate import solve_ivp
import scipy.special as spe
import matplotlib.colors as mcolors
import time
import random
from scipy import constants

def ball_volume(N, D):
    # N random points in the D-dimensional cube [-1, 1]^D -> shape (N, D)
    points = rng.uniform(-1., 1., size=(N, D))
    # Squared norm of each point -> shape (N,)
    r2 = np.sum(points**2, axis=1)
    # Indicator w(x): fraction of points with r^2 <= 1, multiplied by box volume 2^D
    return (2.**D) * np.mean(r2 <= 1.)