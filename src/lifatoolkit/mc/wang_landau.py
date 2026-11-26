"""Amostragem de Wang-Landau."""
import numpy as np

from lifatoolkit.core.base import Simulation, State
from lifatoolkit.potentials import LennardJones


class WangLandau(Simulation):
    name = "wang-landau"

    def __init__(self, state: State, box, bins=100, e_min=-10.0, e_max=10.0, sigma=1.0, epsilon=1.0):
        super().__init__(state, box=box, bins=bins, e_min=e_min, e_max=e_max)
        self.box = np.asarray(box, dtype=float)
        self.potential = LennardJones(sigma, epsilon, self.box)
        self.dos = np.zeros(bins)
        self.hist = np.zeros(bins)
        self.ln_f = 1.0
        self.state.extra["energy"] = self.potential.energy(self.state)

    def _bin(self, energy: float) -> int:
        idx = int((energy - self.params["e_min"]) / (self.params["e_max"] - self.params["e_min"]) * self.params["bins"])
        return int(np.clip(idx, 0, self.params["bins"] - 1))

    def step(self) -> None:
        n = self.state.positions.shape[1]
        i = np.random.randint(n)
        old = self.state.positions[:, i].copy()
        old_e = self.state.extra["energy"]

        self.state.positions[:, i] += np.random.uniform(-0.1, 0.1, 3)
        new_e = self.potential.energy(self.state)

        b_old, b_new = self._bin(old_e), self._bin(new_e)
        if np.random.rand() < np.exp(self.dos[b_old] - self.dos[b_new]):
            self.state.extra["energy"] = new_e
            self.dos[b_new] += self.ln_f
            self.hist[b_new] += 1
        else:
            self.state.positions[:, i] = old
            self.dos[b_old] += self.ln_f
            self.hist[b_old] += 1

    def observables(self) -> dict:
        return {"step": self.step_count, "ln_f": self.ln_f, "flatness": float(self.hist.std())}
