"""Integradores de equacoes de movimento."""
from abc import ABC, abstractmethod

import numpy as np

from lifatoolkit.core.base import State


class Integrator(ABC):
    name: str = "base"

    def __init__(self, dt: float = 0.001):
        self.dt = dt

    @abstractmethod
    def step(self, state: State, forces: np.ndarray) -> None:
        """Atualiza posicoes e velocidades in-place."""


class VelocityVerlet(Integrator):
    name = "velocity-verlet"

    def step(self, state: State, forces: np.ndarray) -> None:
        state.velocities += 0.5 * self.dt * forces
        state.positions += self.dt * state.velocities


class Langevin(Integrator):
    name = "langevin"

    def __init__(self, dt: float = 0.001, gamma: float = 1.0, temperature: float = 1.0):
        super().__init__(dt)
        self.gamma = gamma
        self.temperature = temperature

    def step(self, state: State, forces: np.ndarray) -> None:
        noise = np.random.normal(size=state.velocities.shape)
        state.velocities += self.dt * (forces - self.gamma * state.velocities)
        state.velocities += np.sqrt(2.0 * self.gamma * self.temperature * self.dt) * noise
        state.positions += self.dt * state.velocities
