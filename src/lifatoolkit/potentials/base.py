"""Potenciais de interacao."""
from abc import ABC, abstractmethod

import numpy as np

from lifatoolkit.core.base import State


class Potential(ABC):
    """Contrato base para qualquer potencial."""

    name: str = "base"

    @abstractmethod
    def energy(self, state: State) -> float:
        """Energia total do sistema."""

    @abstractmethod
    def forces(self, state: State) -> np.ndarray:
        """Forcas com forma (3, N)."""
