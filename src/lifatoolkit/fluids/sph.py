"""Smoothed Particle Hydrodynamics."""
import numpy as np

from lifatoolkit.core.base import Simulation, State


class SPH(Simulation):
    name = "sph"

    def __init__(self, state: State, h=1.0, rho0=1.0, dt=0.01):
        super().__init__(state, h=h, rho0=rho0, dt=dt)

    def _kernel(self, r):
        h = self.params["h"]
        q = r / h
        return np.where(q < 1, (1 - q) ** 3, 0.0)

    def step(self) -> None:
        pos = self.state.positions
        n = pos.shape[1]
        dr = pos[:, :, None] - pos[:, None, :]
        r = np.linalg.norm(dr, axis=0)
        np.fill_diagonal(r, np.inf)
        w = self._kernel(r)
        self.state.extra["density"] = w.sum(axis=1)
        acc = np.einsum("ijn,ij->in", dr, w) / max(n, 1)
        self.state.velocities += self.params["dt"] * acc
        self.state.positions += self.params["dt"] * self.state.velocities

    def observables(self) -> dict:
        dens = self.state.extra.get("density")
        return {"step": self.step_count, "rho_mean": float(np.mean(dens)) if dens is not None else 0.0}
