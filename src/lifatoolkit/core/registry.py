"""Registro de simulacoes via entry_points."""
import warnings
from importlib.metadata import entry_points

from lifatoolkit.core.base import Simulation

_GROUP = "lifatoolkit.simulations"
_CACHE: dict[str, type[Simulation]] | None = None


def _load() -> dict[str, type[Simulation]]:
    global _CACHE
    if _CACHE is None:
        _CACHE = {}
        for ep in entry_points(group=_GROUP):
            try:
                _CACHE[ep.name] = ep.load()
            except Exception as exc:  # noqa: BLE001 - entry points may fail with plugin-specific exceptions
                warnings.warn(f"Falha ao carregar simulacao '{ep.name}': {exc}")
    return _CACHE


def create(name: str, **kwargs) -> Simulation:
    registry = _load()
    if name not in registry:
        raise KeyError(f"Simulacao '{name}' nao encontrada. Disponiveis: {sorted(registry)}")
    return registry[name](**kwargs)


def available() -> list[str]:
    return sorted(_load())


def reload() -> None:
    global _CACHE
    _CACHE = None
