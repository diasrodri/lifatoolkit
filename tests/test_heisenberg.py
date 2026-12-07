import numpy as np
import pytest

from lifatoolkit import State
from lifatoolkit.spins import Heisenberg


def test_square_lattice_uses_four_periodic_neighbors():
    rng = np.random.default_rng(42)
    spins = rng.normal(size=(3, 9))
    spins /= np.linalg.norm(spins, axis=0)
    lattice_shape = (3, 3)
    j = 0.7
    field = 0.2
    dt = 0.01
    simulation = Heisenberg(
        State(spins=spins.copy()),
        j=j,
        field=field,
        dt=dt,
        lattice_shape=lattice_shape,
    )

    grid = spins.reshape(3, *lattice_shape)
    neighbor_sum = (
        np.roll(grid, 1, axis=1)
        + np.roll(grid, -1, axis=1)
        + np.roll(grid, 1, axis=2)
        + np.roll(grid, -1, axis=2)
    ).reshape(spins.shape)
    effective_field = j * neighbor_sum + field * np.array([[0.0], [0.0], [1.0]])
    expected = spins + dt * np.cross(spins.T, effective_field.T).T
    expected /= np.linalg.norm(expected, axis=0)

    simulation.step()

    np.testing.assert_allclose(simulation.state.spins, expected)


def test_square_lattice_observables():
    spins = np.zeros((3, 4))
    spins[2] = 1.0
    simulation = Heisenberg(
        State(spins=spins),
        j=1.0,
        field=0.5,
        lattice_shape=(2, 2),
    )

    observables = simulation.observables()

    assert observables["magnetization"] == pytest.approx(1.0)
    assert observables["magnetization_magnitude"] == pytest.approx(1.0)
    assert observables["energy_per_spin"] == pytest.approx(-2.5)
    assert observables["energy"] == pytest.approx(-10.0)


def test_square_lattice_rejects_mismatched_spin_count():
    with pytest.raises(ValueError, match="number of spins"):
        Heisenberg(State(spins=np.zeros((3, 8))), lattice_shape=(3, 3))
