"""Dinamica de spins pela equacao de Landau-Lifshitz-Gilbert."""
import numpy as np

from lifatoolkit.core.base import State
from lifatoolkit.spins.heisenberg import Heisenberg
from lifatoolkit.spins.integrators import RungeKutta4


class LandauLifshitzGilbert(Heisenberg):
    name = "llg"

    def __init__(
        self,
        state: State,
        j: float = 1.0,
        field: float = 0.0,
        dt: float = 0.01,
        lattice_shape: tuple[int, int] | None = None,
        alpha: float = 0.1,
        gamma: float = 1.0,
        integrator: RungeKutta4 | None = None,
    ):
        if alpha < 0.0:
            raise ValueError("alpha must be non-negative.")
        if gamma <= 0.0:
            raise ValueError("gamma must be positive.")

        super().__init__(state, j=j, field=field, dt=dt, lattice_shape=lattice_shape)
        self.alpha = alpha
        self.gamma = gamma
        self.integrator = RungeKutta4() if integrator is None else integrator
        self.params.update(alpha=alpha, gamma=gamma)

    def _derivative(self, spins: np.ndarray) -> np.ndarray:
        effective_field = self._effective_field(spins)
        precession = np.cross(spins.T, effective_field.T).T
        damping = np.cross(spins.T, precession.T).T
        return -self.gamma * (precession + self.alpha * damping) / (1.0 + self.alpha**2)

    def step(self) -> None:
        spins = self._current_spins()
        updated_spins = self.integrator.step(self._derivative, spins, self.params["dt"])
        norms = np.linalg.norm(updated_spins, axis=0)
        if not np.all(np.isfinite(norms)) or np.any(norms == 0.0):
            raise FloatingPointError("The LLG integrator produced an invalid spin magnitude.")
        self.state.spins = updated_spins / norms
