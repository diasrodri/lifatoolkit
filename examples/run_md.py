"""Exemplo: dinamica molecular com Lennard-Jones."""
import numpy as np

from lifatoolkit import State, available, create

print("Simulacoes disponiveis:", available())

state = State(
    positions=np.random.rand(3, 100) * 10.0,
    velocities=np.zeros((3, 100)),
)

sim = create("md", state=state, box=[10.0, 10.0, 10.0], ensemble="NVT")
sim.run(100)
print(sim.observables())
