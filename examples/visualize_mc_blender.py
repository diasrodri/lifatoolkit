"""Cria uma cena Blender animada com as configuracoes amostradas do Metropolis."""
import sys
from pathlib import Path

import numpy as np
from blender_visualization import render_particle_trajectory


def main() -> None:
    arguments = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    if len(arguments) != 1:
        raise SystemExit(
            "Uso: pixi run -e blender python examples/visualize_mc_blender.py "
            "outputDATA/AAAA_MM_DD_HH_MM_SS"
        )

    output_dir = Path(arguments[0])
    with np.load(output_dir / "mc_metropolis.npz") as results:
        positions = results["positions"]
        types = results["types"]

    blend_path, video_path = render_particle_trajectory(
        positions,
        types,
        output_dir,
        "mc_metropolis",
    )
    print(f"Cena salva em {blend_path}; video exportado para {video_path}")


if __name__ == "__main__":
    main()
