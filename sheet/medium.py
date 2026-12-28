"""Excitable sheet adapted from neuron2025/experiments/propagation (see LICENSE)."""
import math
import numpy as np
from scipy.ndimage import gaussian_filter


class Sheet:
    def __init__(self, size=81, seed=11, dt=.005):
        self.rng = np.random.default_rng(seed)
        self.dt = dt
        self.q = np.full((size, size), .30)
        self.flame = np.zeros_like(self.q)
        self.energy = np.ones_like(self.q)
        x = np.arange(-6, 7)
        self.own = np.exp(-.5 * (x / 1.5)**2).sum()**-2

    def strike(self, mask):
        ready = mask & (self.flame == 0) & (self.energy >= .12)
        self.flame[ready] = .12
        return ready

    def step(self):
        f, e = self.flame, self.energy
        light = .5 * np.clip((f - self.q + .02) / .04, 0, 1)
        light *= self.rng.uniform(.99, 1.01, f.shape)
        incident = 16 * (gaussian_filter(light, 1.5, radius=6, mode="constant")
                         - self.own * light)
        update = self.rng.random(f.shape) < .8
        fired = self.strike(update & (incident >= .2))
        f[update & (f < .06)] = 0
        h = self.dt / .8
        burning = update & (f > 0)
        f[burning] += (e[burning] - f[burning]) * (-math.expm1(-h))
        e[burning] -= 3 * h * f[burning]
        f[burning & (e <= 0)] = 0
        e[update] = np.clip(e[update], 0, 1-.144*h) + .144*h
        return fired, incident
