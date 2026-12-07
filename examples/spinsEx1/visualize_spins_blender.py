"""Cria uma cena Blender animada dos spins na rede quadrada."""
import sys
from pathlib import Path

import numpy as np

from examples.common.blender_visualization import render_spin_trajectory


def main() -> None:
    arguments = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    if len(arguments) != 1:
        raise SystemExit(
            "Uso: pixi run -e blender python -m "
            "examples.spinsEx1.visualize_spins_blender outputDATA/AAAA_MM_DD_HH_MM_SS"
        )

    output_dir = Path(arguments[0])
    data_path = output_dir / "heisenberg_spins.npz"
    if not data_path.is_file():
        raise FileNotFoundError(f"Arquivo de spins nao encontrado: {data_path}")

    with np.load(data_path) as results:
        spins = results["spins"]

    blend_path, video_path = render_spin_trajectory(
        spins,
        output_dir,
        "heisenberg_spins",
    )
    print(f"Cena salva em {blend_path}; video exportado para {video_path}")


if __name__ == "__main__":
    main()
