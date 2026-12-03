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
        self.attempted_moves = 0
        self.accepted_moves = 0
        self.state.extra["energy"] = self.potential.energy(self.state)

    def step(self) -> None:
        self.attempted_moves += 1
        n = self.state.positions.shape[1]
        i = np.random.randint(n)
        old = self.state.positions[:, i].copy()
        old_e = self.state.extra["energy"]

        self.state.positions[:, i] += np.random.uniform(-self.params["step_size"], self.params["step_size"], 3)
        new_e = self.potential.energy(self.state)
        delta = new_e - old_e

        if delta < 0 or np.random.rand() < np.exp(-delta / self.params["temperature"]):
            self.state.extra["energy"] = new_e
            self.accepted_moves += 1
        else:
            self.state.positions[:, i] = old

    def observables(self) -> dict:
        acceptance_ratio = (
            self.accepted_moves / self.attempted_moves if self.attempted_moves else 0.0
        )
        return {
            "step": self.step_count,
            "energy": float(self.state.extra["energy"]),
            "accepted_moves": self.accepted_moves,
            "attempted_moves": self.attempted_moves,
            "acceptance_ratio": acceptance_ratio,
        }
