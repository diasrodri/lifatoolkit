"""Executa Metropolis para 10 particulas e salva amostras e observaveis."""
import numpy as np

from lifatoolkit import State, create

N_PARTICLES = 10
MC_STEPS = 1000
SAMPLE_INTERVAL = 10
TEMPERATURE = 1.0
RANDOM_SEED = 42

box = np.array([6.0, 6.0, 6.0])
positions = np.array(
    [
        [1.2 + 1.5 * (i % 3), 1.2 + 1.5 * ((i // 3) % 3), 1.2 + 1.5 * (i // 9)]
        for i in range(N_PARTICLES)
    ]
).T
state = State(
    positions=positions,
    masses=np.ones(N_PARTICLES),
    types=np.zeros(N_PARTICLES, dtype=int),
)

np.random.seed(RANDOM_SEED)
simulation = create(
    "metropolis",
    state=state,
    box=box,
    temperature=TEMPERATURE,
    step_size=0.1,
)

sampled_steps = [0]
sampled_positions = [state.positions.copy()]
sampled_observables = [simulation.observables()]
for mc_step in range(1, MC_STEPS + 1):
    simulation.run(1)
    if mc_step % SAMPLE_INTERVAL == 0:
        sampled_steps.append(mc_step)
        sampled_positions.append(np.mod(state.positions, box[:, np.newaxis]))
        sampled_observables.append(simulation.observables())

if simulation.output_dir is None:
    raise RuntimeError("A pasta de saida nao foi criada pela simulacao.")

energies = np.array([sample["energy"] for sample in sampled_observables])
output_path = simulation.output_dir / "mc_metropolis.npz"
np.savez_compressed(
    output_path,
    steps=np.array(sampled_steps, dtype=int),
    positions=np.stack(sampled_positions),
    energy=energies,
    energy_per_particle=energies / N_PARTICLES,
    accepted_moves=np.array([sample["accepted_moves"] for sample in sampled_observables]),
    attempted_moves=np.array([sample["attempted_moves"] for sample in sampled_observables]),
    acceptance_ratio=np.array(
        [sample["acceptance_ratio"] for sample in sampled_observables]
    ),
    temperature=TEMPERATURE,
    box=box,
    masses=state.masses,
    types=state.types,
    random_seed=RANDOM_SEED,
)
print(f"{simulation.observables()} - dados salvos em {output_path}")
