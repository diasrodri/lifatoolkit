"""Sistemas quanticos fechados."""
import numpy as np

from lifatoolkit.core.base import Simulation, State


class QuantumClosed(Simulation):
    name = "quantum-closed"

    def __init__(self, state: State, hamiltonian=None, dt=0.01):
        super().__init__(state, dt=dt)
        self.h = np.eye(2) if hamiltonian is None else np.asarray(hamiltonian, dtype=complex)
        self.psi = np.array([1.0, 0.0], dtype=complex)

    def step(self) -> None:
        u = np.eye(self.h.shape[0]) - 1j * self.params["dt"] * self.h
        self.psi = u @ self.psi
        self.psi /= np.linalg.norm(self.psi)

    def observables(self) -> dict:
        return {"step": self.step_count, "norm": float(np.linalg.norm(self.psi))}
