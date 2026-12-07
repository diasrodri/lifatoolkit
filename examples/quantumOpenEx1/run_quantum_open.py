"""Simula dois niveis com evolucao coerente e decaimento de amplitude."""
import numpy as np

from lifatoolkit import State, create

OMEGA = 1.0
DECAY_RATE = 0.6
DT = 0.001
N_STEPS = 40000
SAMPLE_INTERVAL = 2
sigma_x = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
sigma_z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)

hamiltonian = 0.5 * OMEGA * sigma_x + sigma_z
lowering_operator = np.array([[0.0, 1.0], [0.0, 0.0]], dtype=complex)
simulation = create(
    "quantum-open",
    state=State(),
    hamiltonian=hamiltonian,
    collapse_ops=[np.sqrt(DECAY_RATE) * lowering_operator],
    dt=DT,
)

sampled_steps = [0]
sampled_states = [simulation.rho.copy()]
sampled_trace = [float(np.trace(simulation.rho).real)]
sampled_purity = [float(np.trace(simulation.rho @ simulation.rho).real)]
sampled_energy = [float(np.trace(simulation.rho @ hamiltonian).real)]
for step in range(1, N_STEPS + 1):
    simulation.run(1)
    if step % SAMPLE_INTERVAL == 0:
        density_matrix = simulation.rho.copy()
        sampled_steps.append(step)
        sampled_states.append(density_matrix)
        sampled_trace.append(float(np.trace(density_matrix).real))
        sampled_purity.append(float(np.trace(density_matrix @ density_matrix).real))
        sampled_energy.append(float(np.trace(density_matrix @ hamiltonian).real))

if simulation.output_dir is None:
    raise RuntimeError("A pasta de saida nao foi criada pela simulacao.")

density_matrices = np.stack(sampled_states)
data_path = simulation.output_dir / "quantum_open.npz"
np.savez_compressed(
    data_path,
    steps=np.asarray(sampled_steps, dtype=int),
    times=np.asarray(sampled_steps, dtype=float) * DT,
    density_matrices=density_matrices,
    populations=np.diagonal(density_matrices, axis1=1, axis2=2).real,
    trace=np.asarray(sampled_trace),
    purity=np.asarray(sampled_purity),
    energy=np.asarray(sampled_energy),
    hamiltonian=hamiltonian,
    decay_rate=DECAY_RATE,
    omega=OMEGA,
    dt=DT,
)
print(f"{simulation.observables()} - dados salvos em {data_path}")
