"""Simula um escoamento bidimensional simples com SPH."""
import numpy as np

from lifatoolkit import State, create

GRID_SIZE = 8
N_PARTICLES = GRID_SIZE**2
N_STEPS = 40000
SAMPLE_INTERVAL = 100
DT = 0.001
SMOOTHING_LENGTH = 1.2

axis = np.linspace(0.5, 5.75, GRID_SIZE)
x_grid, y_grid = np.meshgrid(axis, axis)
positions = np.vstack(
    (x_grid.ravel(), y_grid.ravel(), np.zeros(N_PARTICLES))
)
center_x = float(np.mean(axis))
center_y = center_x
velocities = np.vstack(
    (
        -0.12 * (y_grid.ravel() - center_y),
        0.12 * (x_grid.ravel() - center_x),
        np.zeros(N_PARTICLES),
    )
)
types = np.zeros(N_PARTICLES, dtype=int)
state = State(positions=positions, velocities=velocities, types=types)
simulation = create(
    "sph",
    state=state,
    h=SMOOTHING_LENGTH,
    rho0=1.0,
    dt=DT,
)

sampled_steps = []
sampled_positions = []
sampled_densities = []
sampled_mean_density = []
for step in range(1, N_STEPS + 1):
    simulation.run(1)
    if step % SAMPLE_INTERVAL == 0:
        density = state.extra["density"].copy()
        sampled_steps.append(step)
        sampled_positions.append(state.positions.copy())
        sampled_densities.append(density)
        sampled_mean_density.append(float(np.mean(density)))

if simulation.output_dir is None:
    raise RuntimeError("A pasta de saida nao foi criada pela simulacao.")

data_path = simulation.output_dir / "sph_grid.npz"
np.savez_compressed(
    data_path,
    steps=np.asarray(sampled_steps, dtype=int),
    positions=np.stack(sampled_positions),
    density=np.stack(sampled_densities),
    mean_density=np.asarray(sampled_mean_density),
    types=types,
    grid_shape=np.asarray((GRID_SIZE, GRID_SIZE), dtype=int),
    dt=DT,
    smoothing_length=SMOOTHING_LENGTH,
)
print(f"{simulation.observables()} - dados salvos em {data_path}")
