"""Dinamica de spins de Heisenberg."""
import numpy as np

from lifatoolkit.core.base import Simulation, State


class Heisenberg(Simulation):
    name = "heisenberg"

    def __init__(self, state: State, j=1.0, field=0.0, dt=0.01):
        super().__init__(state, j=j, field=field, dt=dt)
        if self.state.spins is None:
            self.state.spins = np.random.normal(size=(3, 10))
            self.state.spins /= np.linalg.norm(self.state.spins, axis=0)

    def step(self) -> None:
        s = self.state.spins
        h_eff = self.params["j"] * np.roll(s, 1, axis=1) + self.params["field"] * np.array([[0.0], [0.0], [1.0]])
        ds = np.cross(s.T, h_eff.T).T
        self.state.spins = s + self.params["dt"] * ds
        self.state.spins /= np.linalg.norm(self.state.spins, axis=0)

    def observables(self) -> dict:
        return {"step": self.step_count, "magnetization": float(np.mean(self.state.spins[2]))}
