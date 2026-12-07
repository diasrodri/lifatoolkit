"""Cria uma cena Blender animada para o exemplo mdEx1."""
import sys
from pathlib import Path

import numpy as np

from examples.common.blender_visualization import render_particle_trajectory


def main() -> None:
    arguments = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    if len(arguments) != 1:
        raise SystemExit(
            "Uso: pixi run -e blender python -m examples.mdEx1.visualize_md_blender "
            "outputDATA/AAAA_MM_DD_HH_MM_SS"
        )

    output_dir = Path(arguments[0])
    with np.load(output_dir / "md_trajectory.npz") as trajectory:
        positions = trajectory["positions"]
        types = trajectory["types"]

    blend_path, video_path = render_particle_trajectory(
        positions,
        types,
        output_dir,
        "md_simulation",
    )
    print(f"Cena salva em {blend_path}; video exportado para {video_path}")


if __name__ == "__main__":
    main()
