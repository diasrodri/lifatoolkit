from datetime import datetime

import lifatoolkit.core.base as core_base
from lifatoolkit import State
from lifatoolkit.core.base import Simulation


class NoOpSimulation(Simulation):
    def step(self) -> None:
        pass


def test_run_creates_unique_timestamped_output_directories(tmp_path, monkeypatch):
    class FixedDateTime(datetime):
        @classmethod
        def now(cls, tz=None):
            return cls(2026, 12, 2, 22, 18, 55)

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(core_base, "datetime", FixedDateTime)

    first = NoOpSimulation(State())
    assert first.output_dir is None
    first.run(1)
    first_output = first.output_dir
    first.run(1)

    second = NoOpSimulation(State()).run(1)

    assert first_output == tmp_path / "outputDATA/2026_12_02_22_18_55"
    assert first_output.is_dir()
    assert first.output_dir == first_output
    assert second.output_dir == tmp_path / "outputDATA/2026_12_02_22_18_55_01"
    assert second.output_dir.is_dir()
