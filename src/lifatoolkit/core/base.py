"""Contratos base do toolkit."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field

import numpy as np


@dataclass
class State:
    """Estado generico compartilhado por todas as fisicas."""

    positions: np.ndarray | None = None
    velocities: np.ndarray | None = None
    spins: np.ndarray | None = None
    extra: dict = field(default_factory=dict)

    def copy(self) -> "State":
        return State(
            positions=None if self.positions is None else self.positions.copy(),
            velocities=None if self.velocities is None else self.velocities.copy(),
            spins=None if self.spins is None else self.spins.copy(),
            extra=dict(self.extra),
        )


class Simulation(ABC):
    """Contrato base de qualquer simulacao do toolkit."""

    name: str = "base"

    def __init__(self, state: State, **params):
        self.state = state
        self.params = params
        self.step_count = 0

    @abstractmethod
    def step(self) -> None:
        """Avanca um passo de simulacao."""

    def run(self, n_steps: int) -> "Simulation":
        for _ in range(n_steps):
            self.step()
            self.step_count += 1
        return self

    def observables(self) -> dict:
        return {"step": self.step_count}

    def __repr__(self) -> str:
        return f"{type(self).__name__}(step={self.step_count}, params={self.params})"
