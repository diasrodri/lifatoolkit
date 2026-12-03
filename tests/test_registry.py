import numpy as np
import pytest

from lifatoolkit import State, available, create


def test_available_not_empty():
    assert "md" in available()


def test_create_unknown_raises():
    with pytest.raises(KeyError):
        create("nao-existe")


def test_md_runs(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    state = State(positions=np.random.rand(3, 20) * 5.0, velocities=np.zeros((3, 20)))
    sim = create("md", state=state, box=[5.0, 5.0, 5.0])
    sim.run(10)
    assert sim.step_count == 10
