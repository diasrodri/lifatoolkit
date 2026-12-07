"""Integradores numericos para dinamica de spins."""
from collections.abc import Callable

import numpy as np


class RungeKutta4:
    """Integrador explicito de quarta ordem para sistemas de EDOs."""

    name = "runge-kutta-4"

    def step(
        self,
        derivative: Callable[[np.ndarray], np.ndarray],
        state: np.ndarray,
        dt: float,
    ) -> np.ndarray:
        k1 = derivative(state)
        k2 = derivative(state + 0.5 * dt * k1)
        k3 = derivative(state + 0.5 * dt * k2)
        k4 = derivative(state + dt * k3)
        return state + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
