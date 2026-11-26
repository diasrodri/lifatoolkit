"""Ponte com o Blender (modo headless)."""
import subprocess
from pathlib import Path

import numpy as np


def export_obj(positions: np.ndarray, path: Path) -> Path:
    """Exporta posicoes como nuvem de pontos OBJ."""
    path = Path(path)
    with path.open("w") as fh:
        for i in range(positions.shape[1]):
            fh.write(f"v {positions[0, i]} {positions[1, i]} {positions[2, i]}\n")
    return path


def render_frames(frames_dir: Path, script: Path, out: Path) -> None:
    """Renderiza no Blender em modo background."""
    subprocess.run(
        ["blender", "--background", "--python", str(script), "--", str(frames_dir), str(out)],
        check=True,
    )
