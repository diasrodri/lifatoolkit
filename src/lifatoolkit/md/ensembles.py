"""Dinamica molecular classica."""
import numpy as np

from lifatoolkit._fortran import _md_core
from lifatoolkit.core.base import Simulation, State
from lifatoolkit.md.integrators import Integrator, VelocityVerlet


class MolecularDynamics(Simulation):
    name = "md"

    def __init__(
        self,
        state: State,
        box,
        sigma: float = 1.0,
        epsilon: float = 1.0,
        dt: float = 0.001,
        ensemble: str = "NVE",
        integrator: Integrator | None = None,
    ):
        super().__init__(state, box=box, sigma=sigma, epsilon=epsilon, dt=dt, ensemble=ensemble)
        self.box = np.asarray(box, dtype=float)
        self.integrator = integrator or VelocityVerlet(dt=dt)

    def step(self) -> None:
        if _md_core is not None:
            forces, energy = _md_core.lj_forces(
                self.state.positions, self.box, self.params["sigma"], self.params["epsilon"]
            )
        else:
            from lifatoolkit.potentials import LennardJones

            pot = LennardJones(self.params["sigma"], self.params["epsilon"], self.box)
            forces = pot.forces(self.state)
            energy = pot.energy(self.state)

        self.state.extra["forces"] = forces
        self.state.extra["energy"] = energy
        self.integrator.step(self.state, forces)

    def observables(self) -> dict:
        return {
            "step": self.step_count,
            "energy": float(self.state.extra.get("energy", 0.0)),
            "ensemble": self.params["ensemble"],
        }
