"""Simula a dinamica LLG dissipativa em uma rede quadrada periodica."""
import numpy as np

from lifatoolkit import State, create
from lifatoolkit.spins import RungeKutta4

GRID_SHAPE = (8, 8)
N_SPINS = GRID_SHAPE[0] * GRID_SHAPE[1]
N_STEPS = 40000
SAMPLE_INTERVAL = 100
J = 1.0
FIELD = 0.15
DT = 0.001
ALPHA = 0.2
GAMMA = 1.0
RANDOM_SEED = 42

rng = np.random.default_rng(RANDOM_SEED)
spins = rng.normal(scale=0.25, size=(3, N_SPINS))
spins[2] += 1.0
spins /= np.linalg.norm(spins, axis=0)

state = State(spins=spins)
simulation = create(
    "llg",
    state=state,
    j=J,
    field=FIELD,
    dt=DT,
    lattice_shape=GRID_SHAPE,
    alpha=ALPHA,
    gamma=GAMMA,
    integrator=RungeKutta4(),
)

sampled_steps = [0]
sampled_spins = [state.spins.reshape(3, *GRID_SHAPE).copy()]
sampled_observables = [simulation.observables()]
for step in range(1, N_STEPS + 1):
    simulation.run(1)
    if step % SAMPLE_INTERVAL == 0:
        sampled_steps.append(step)
        sampled_spins.append(state.spins.reshape(3, *GRID_SHAPE).copy())
        sampled_observables.append(simulation.observables())

if simulation.output_dir is None:
    raise RuntimeError("A pasta de saida nao foi criada pela simulacao.")

observables_path = simulation.output_dir / "heisenberg_spins.npz"
magnetization = np.stack(
    [sample["magnetization_vector"] for sample in sampled_observables]
)
energy = np.array([sample["energy"] for sample in sampled_observables])
np.savez_compressed(
    observables_path,
    steps=np.array(sampled_steps, dtype=int),
    spins=np.stack(sampled_spins),
    magnetization=magnetization,
    magnetization_magnitude=np.array(
        [sample["magnetization_magnitude"] for sample in sampled_observables]
    ),
    energy=energy,
    energy_per_spin=np.array(
        [sample["energy_per_spin"] for sample in sampled_observables]
    ),
    grid_shape=np.asarray(GRID_SHAPE, dtype=int),
    j=J,
    field=FIELD,
    dt=DT,
    alpha=ALPHA,
    gamma=GAMMA,
    random_seed=RANDOM_SEED,
)
print(f"{simulation.observables()} - dados salvos em {observables_path}")
