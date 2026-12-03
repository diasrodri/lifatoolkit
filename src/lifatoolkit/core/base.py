"""Contratos base do toolkit."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

import numpy as np


@dataclass
class State:
    """Estado generico compartilhado por todas as fisicas."""

    positions: np.ndarray | None = None
    velocities: np.ndarray | None = None
    spins: np.ndarray | None = None
    extra: dict = field(default_factory=dict)
    masses: np.ndarray | None = None
    types: np.ndarray | None = None

    def copy(self) -> "State":
        return State(
            positions=None if self.positions is None else self.positions.copy(),
            velocities=None if self.velocities is None else self.velocities.copy(),
            spins=None if self.spins is None else self.spins.copy(),
            extra=dict(self.extra),
            masses=None if self.masses is None else self.masses.copy(),
            types=None if self.types is None else self.types.copy(),
        )


class Simulation(ABC):
    """Contrato base de qualquer simulacao do toolkit."""

    name: str = "base"

    def __init__(self, state: State, **params):
        self.state = state
        self.params = params
        self.step_count = 0
        self.output_dir: Path | None = None

    @staticmethod
    def _create_output_dir() -> Path:
        root = Path.cwd() / "outputDATA"
        root.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
        candidate = root / timestamp
        suffix = 1
        while True:
            try:
                candidate.mkdir()
            except FileExistsError:
                candidate = root / f"{timestamp}_{suffix:02d}"
                suffix += 1
            else:
                return candidate

    @abstractmethod
    def step(self) -> None:
        """Avanca um passo de simulacao."""

    def run(self, n_steps: int) -> "Simulation":
        if self.output_dir is None:
            self.output_dir = self._create_output_dir()
        for _ in range(n_steps):
            self.step()
            self.step_count += 1
        return self

    def observables(self) -> dict:
        return {"step": self.step_count}

    def __repr__(self) -> str:
        return f"{type(self).__name__}(step={self.step_count}, params={self.params})"
