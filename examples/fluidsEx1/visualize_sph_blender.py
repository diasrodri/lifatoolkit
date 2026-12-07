"""Gera uma animacao Blender da trajetoria SPH."""
import sys
from pathlib import Path

import numpy as np

from examples.common.blender_visualization import render_particle_trajectory


def main() -> None:
    arguments = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    if len(arguments) != 1:
        raise SystemExit(
            "Uso: pixi run -e blender python -m "
            "examples.fluidsEx1.visualize_sph_blender outputDATA/AAAA_MM_DD_HH_MM_SS"
        )

    output_dir = Path(arguments[0])
    data_path = output_dir / "sph_grid.npz"
    if not data_path.is_file():
        raise FileNotFoundError(f"Arquivo de dados SPH nao encontrado: {data_path}")

    with np.load(data_path) as results:
        positions = results["positions"]
        types = results["types"]

    blend_path, video_path = render_particle_trajectory(
        positions,
        types,
        output_dir,
        "sph_grid",
    )
    print(f"Cena salva em {blend_path}; video exportado para {video_path}")


if __name__ == "__main__":
    main()
