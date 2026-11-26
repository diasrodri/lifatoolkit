"""Sistemas quanticos abertos (equacao de Lindblad)."""
import numpy as np

from lifatoolkit.core.base import Simulation, State


class QuantumOpen(Simulation):
    name = "quantum-open"

    def __init__(self, state: State, hamiltonian=None, collapse_ops=None, dt=0.01):
        super().__init__(state, dt=dt)
        self.h = np.eye(2) if hamiltonian is None else np.asarray(hamiltonian, dtype=complex)
        self.ops = [] if collapse_ops is None else [np.asarray(o, dtype=complex) for o in collapse_ops]
        self.rho = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)

    def step(self) -> None:
        dt = self.params["dt"]
        drho = -1j * (self.h @ self.rho - self.rho @ self.h)
        for op in self.ops:
            adj = op.conj().T
            drho += op @ self.rho @ adj - 0.5 * (adj @ op @ self.rho + self.rho @ adj @ op)
        self.rho = self.rho + dt * drho
        self.rho = 0.5 * (self.rho + self.rho.conj().T)

    def observables(self) -> dict:
        return {"step": self.step_count, "trace": float(np.trace(self.rho).real)}
