"""Monte Carlo com amostragem por importancia (Metropolis)."""
import numpy as np

from lifatoolkit.core.base import Simulation, State
from lifatoolkit.potentials import LennardJones


class Metropolis(Simulation):
    name = "metropolis"

    def __init__(self, state: State, box, temperature=1.0, step_size=0.1, sigma=1.0, epsilon=1.0):
        super().__init__(state, box=box, temperature=temperature, step_size=step_size)
        self.box = np.asarray(box, dtype=float)
        self.potential = LennardJones(sigma, epsilon, self.box)
        self.state.extra["energy"] = self.potential.energy(self.state)

    def step(self) -> None:
        n = self.state.positions.shape[1]
        i = np.random.randint(n)
        old = self.state.positions[:, i].copy()
        old_e = self.state.extra["energy"]

        self.state.positions[:, i] += np.random.uniform(-self.params["step_size"], self.params["step_size"], 3)
        new_e = self.potential.energy(self.state)
        delta = new_e - old_e

        if delta < 0 or np.random.rand() < np.exp(-delta / self.params["temperature"]):
            self.state.extra["energy"] = new_e
        else:
            self.state.positions[:, i] = old

    def observables(self) -> dict:
        return {"step": self.step_count, "energy": float(self.state.extra["energy"])}
