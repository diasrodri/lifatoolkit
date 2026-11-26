"""Modulos Fortran compilados via f2py."""
try:
    from lifatoolkit._fortran import _md_core
except ImportError:  # permite importar o pacote sem a extensao compilada
    _md_core = None

__all__ = ["_md_core"]
