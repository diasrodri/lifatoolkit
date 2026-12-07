"""Dinamica de spins de Heisenberg."""
import numpy as np

from lifatoolkit.core.base import Simulation, State


class Heisenberg(Simulation):
    name = "heisenberg"

    def __init__(
        self,
        state: State,
        j: float = 1.0,
        field: float = 0.0,
        dt: float = 0.01,
        lattice_shape: tuple[int, int] | None = None,
    ):
        if lattice_shape is not None:
            lattice_shape = tuple(lattice_shape)
            if len(lattice_shape) != 2 or any(size < 2 for size in lattice_shape):
                raise ValueError("lattice_shape must contain two dimensions of at least 2.")

        self.lattice_shape = lattice_shape
        super().__init__(state, j=j, field=field, dt=dt, lattice_shape=lattice_shape)
        if self.state.spins is None:
            n_spins = 10 if lattice_shape is None else int(np.prod(lattice_shape))
            self.state.spins = np.random.normal(size=(3, n_spins))
            self.state.spins /= np.linalg.norm(self.state.spins, axis=0)
        elif lattice_shape is not None and self.state.spins.shape != (3, np.prod(lattice_shape)):
            raise ValueError(
                "The number of spins must match the product of lattice_shape dimensions."
            )

    def _current_spins(self) -> np.ndarray:
        spins = self.state.spins
        if spins is None:
            raise RuntimeError("The spin state has not been initialized.")
        return spins

    def _neighbor_sum(self, spins: np.ndarray | None = None) -> np.ndarray:
        if spins is None:
            spins = self._current_spins()
        if self.lattice_shape is None:
            return np.roll(spins, 1, axis=1)

        grid = spins.reshape(3, *self.lattice_shape)
        neighbors = (
            np.roll(grid, 1, axis=1)
            + np.roll(grid, -1, axis=1)
            + np.roll(grid, 1, axis=2)
            + np.roll(grid, -1, axis=2)
        )
        return neighbors.reshape(spins.shape)

    def _effective_field(self, spins: np.ndarray) -> np.ndarray:
        return self.params["j"] * self._neighbor_sum(spins) + self.params["field"] * np.array(
            [[0.0], [0.0], [1.0]]
        )

    def step(self) -> None:
        s = self._current_spins()
        h_eff = self._effective_field(s)
        ds = np.cross(s.T, h_eff.T).T
        self.state.spins = s + self.params["dt"] * ds
        self.state.spins /= np.linalg.norm(self.state.spins, axis=0)

    def observables(self) -> dict:
        spins = self._current_spins()
        magnetization = np.mean(spins, axis=1)
        exchange_energy = -self.params["j"] * np.sum(spins * self._neighbor_sum())
        if self.lattice_shape is not None:
            exchange_energy *= 0.5
        energy = exchange_energy - self.params["field"] * np.sum(spins[2])
        return {
            "step": self.step_count,
            "magnetization": float(magnetization[2]),
            "magnetization_vector": magnetization,
            "magnetization_magnitude": float(np.linalg.norm(magnetization)),
            "energy": float(energy),
            "energy_per_spin": float(energy / spins.shape[1]),
        }
