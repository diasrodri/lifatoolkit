"""Potencial de Lennard-Jones com condicao periodica."""
import numpy as np

from lifatoolkit.core.base import State
from lifatoolkit.potentials.base import Potential


class LennardJones(Potential):
    name = "lennard-jones"

    def __init__(self, sigma: float = 1.0, epsilon: float = 1.0, box=None):
        self.sigma = sigma
        self.epsilon = epsilon
        self.box = None if box is None else np.asarray(box, dtype=float)

    def _pairs(self, state: State):
        pos = state.positions
        n = pos.shape[1]
        dr = pos[:, :, None] - pos[:, None, :]
        if self.box is not None:
            dr -= self.box[:, None, None] * np.rint(dr / self.box[:, None, None])
        r2 = np.sum(dr * dr, axis=0)
        np.fill_diagonal(r2, np.inf)
        return dr, r2, n

    def energy(self, state: State) -> float:
        _, r2, _ = self._pairs(state)
        sr2 = self.sigma**2 / r2
        sr6 = sr2**3
        return float(np.sum(4.0 * self.epsilon * (sr6 * sr6 - sr6)) / 2.0)

    def forces(self, state: State) -> np.ndarray:
        dr, r2, _ = self._pairs(state)
        sr2 = self.sigma**2 / r2
        sr6 = sr2**3
        f = 24.0 * self.epsilon * (2.0 * sr6 * sr6 - sr6) / r2
        np.fill_diagonal(f, 0.0)
        return np.einsum("ijn,ij->in", dr, f)
