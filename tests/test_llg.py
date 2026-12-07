import numpy as np
import pytest

from lifatoolkit import State
from lifatoolkit.spins import LandauLifshitzGilbert, RungeKutta4


def test_runge_kutta_4_has_fourth_order_accuracy_for_exponential():
    integrator = RungeKutta4()

    def derivative(state):
        return state

    initial_state = np.array([1.0])

    coarse = integrator.step(derivative, initial_state, 0.2)[0]
    fine = initial_state.copy()
    for _ in range(2):
        fine = integrator.step(derivative, fine, 0.1)
    exact = np.exp(0.2)
    error_ratio = abs(exact - coarse) / abs(exact - fine[0])

    assert error_ratio == pytest.approx(16.0, rel=0.1)


def test_llg_damping_lowers_energy_and_preserves_spin_norms():
    spins = np.tile(np.array([[1.0], [0.0], [0.0]]), (1, 4))
    simulation = LandauLifshitzGilbert(
        State(spins=spins),
        j=0.0,
        field=1.0,
        dt=0.001,
        lattice_shape=(2, 2),
        alpha=0.3,
    )
    initial_energy = simulation.observables()["energy"]

    for _ in range(10000):
        simulation.step()

    assert simulation.observables()["energy"] < initial_energy
    np.testing.assert_allclose(np.linalg.norm(simulation.state.spins, axis=0), 1.0)


def test_llg_rejects_negative_damping():
    with pytest.raises(ValueError, match="alpha"):
        LandauLifshitzGilbert(State(spins=np.ones((3, 4))), alpha=-0.1)
