import numpy as np

from lifatoolkit import State


def test_state_copy_preserves_independent_mass_and_type_arrays():
    state = State(
        positions=np.zeros((3, 2)),
        masses=np.array([1.0, 2.0]),
        types=np.array([0, 1]),
    )

    copied = state.copy()

    np.testing.assert_array_equal(copied.masses, state.masses)
    np.testing.assert_array_equal(copied.types, state.types)
    assert copied.masses is not state.masses
    assert copied.types is not state.types


def test_velocity_verlet_uses_per_particle_masses():
    state = State(
        positions=np.zeros((3, 2)),
        velocities=np.zeros((3, 2)),
        masses=np.array([1.0, 2.0]),
    )

    from lifatoolkit.md import VelocityVerlet

    VelocityVerlet(dt=0.1).step(state, np.ones((3, 2)))

    np.testing.assert_allclose(state.velocities, [[0.05, 0.025]] * 3)
    np.testing.assert_allclose(state.positions, [[0.005, 0.0025]] * 3)
