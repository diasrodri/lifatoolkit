import numpy as np

from lifatoolkit import State
from lifatoolkit.fluids.sph import SPH


def test_sph_step_updates_density_and_particle_accelerations():
    positions = np.array(
        [
            [0.0, 0.5],
            [0.0, 0.0],
            [0.0, 0.0],
        ]
    )
    state = State(positions=positions.copy(), velocities=np.zeros_like(positions))
    simulation = SPH(state, h=1.0, dt=0.1)

    simulation.step()

    np.testing.assert_allclose(state.extra["density"], [0.125, 0.125])
    assert state.velocities[0, 0] < 0.0
    assert state.velocities[0, 1] > 0.0
    np.testing.assert_allclose(state.velocities[0].sum(), 0.0)
