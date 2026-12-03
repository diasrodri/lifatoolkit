"""Exemplo: dinamica molecular com Lennard-Jones."""
import numpy as np

from lifatoolkit import State, create

n_particles = 10
box = np.array([6.0, 6.0, 6.0])
positions = np.array(
    [
        [1.2 + 1.5 * (i % 3), 1.2 + 1.5 * ((i // 3) % 3), 1.2 + 1.5 * (i // 9)]
        for i in range(n_particles)
    ]
).T
rng = np.random.default_rng(42)

state = State(
    positions=positions,
    velocities=rng.normal(scale=1.7, size=(3, n_particles)),
    masses=np.ones(n_particles),
    types=np.zeros(n_particles, dtype=int),
)

sim = create("md", state=state, box=box, ensemble="NVE")
frames = [state.positions.copy()]
for jj in range(1000):
    sim.run(1)
    if( jj%10 == 0): 
        frames.append(state.positions.copy())

if sim.output_dir is None:
    raise RuntimeError("A pasta de saida nao foi criada pela simulacao.")

trajectory_path = sim.output_dir / "md_trajectory.npz"
np.savez_compressed(
    trajectory_path,
    positions=np.stack(frames),
    masses=state.masses,
    types=state.types,
)
print(f"{sim.observables()} - saida da simulacao em {sim.output_dir}")
