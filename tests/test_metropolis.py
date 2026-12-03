import numpy as np

from lifatoolkit import State, create


def test_metropolis_observables_track_accepted_and_attempted_moves(monkeypatch):
    state = State(
        positions=np.array(
            [
                [1.0, 3.0],
                [1.0, 1.0],
                [1.0, 1.0],
            ]
        )
    )
    simulation = create(
        "metropolis",
        state=state,
        box=[10.0, 10.0, 10.0],
        temperature=1.0,
        step_size=0.01,
    )
    monkeypatch.setattr(np.random, "randint", lambda n: 0)
    monkeypatch.setattr(np.random, "uniform", lambda low, high, size: np.zeros(size))

    simulation.step()
    observables = simulation.observables()

    assert observables["attempted_moves"] == 1
    assert observables["accepted_moves"] == 1
    assert observables["acceptance_ratio"] == 1.0
