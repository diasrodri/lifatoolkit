"""Integradores de equacoes de movimento."""
from abc import ABC, abstractmethod

import numpy as np

from lifatoolkit.core.base import State


def _inverse_masses(state: State) -> np.ndarray | float:
    if state.masses is None:
        return 1.0
    return 1.0 / state.masses[np.newaxis, :]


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
        state.velocities += 0.5 * self.dt * forces * _inverse_masses(state)
        state.positions += self.dt * state.velocities


class Langevin(Integrator):
    name = "langevin"

    def __init__(self, dt: float = 0.001, gamma: float = 1.0, temperature: float = 1.0):
        super().__init__(dt)
        self.gamma = gamma
        self.temperature = temperature

    def step(self, state: State, forces: np.ndarray) -> None:
        noise = np.random.normal(size=state.velocities.shape)
        inverse_masses = _inverse_masses(state)
        state.velocities += self.dt * (forces * inverse_masses - self.gamma * state.velocities)
        state.velocities += np.sqrt(
            2.0 * self.gamma * self.temperature * self.dt * inverse_masses
        ) * noise
        state.positions += self.dt * state.velocities
