"""Simula a evolucao coerente de um sistema quantico de dois niveis."""
import numpy as np

from lifatoolkit import State, create

OMEGA = 1.0
DT = 0.0001
N_STEPS = 500000
SAMPLE_INTERVAL = 50
sigma_x = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
sigma_z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)

hamiltonian = sigma_z + 0.5 * OMEGA * sigma_x
simulation = create(
    "quantum-closed",
    state=State(),
    hamiltonian=hamiltonian,
    dt=DT,
)

sampled_steps = [0]
sampled_states = [simulation.psi.copy()]
sampled_energy = [float(np.vdot(simulation.psi, hamiltonian @ simulation.psi).real)]
for step in range(1, N_STEPS + 1):
    simulation.run(1)
    if step % SAMPLE_INTERVAL == 0:
        sampled_steps.append(step)
        sampled_states.append(simulation.psi.copy())
        sampled_energy.append(
            float(np.vdot(simulation.psi, hamiltonian @ simulation.psi).real)
        )

if simulation.output_dir is None:
    raise RuntimeError("A pasta de saida nao foi criada pela simulacao.")

states = np.stack(sampled_states)
data_path = simulation.output_dir / "quantum_closed.npz"
np.savez_compressed(
    data_path,
    steps=np.asarray(sampled_steps, dtype=int),
    times=np.asarray(sampled_steps, dtype=float) * DT,
    wavefunction=states,
    probabilities=np.abs(states) ** 2,
    norm=np.linalg.norm(states, axis=1),
    energy=np.asarray(sampled_energy),
    hamiltonian=hamiltonian,
    omega=OMEGA,
    dt=DT,
)
print(f"{simulation.observables()} - dados salvos em {data_path}")
