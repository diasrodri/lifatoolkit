"""Gera uma animacao Blender das probabilidades do sistema quantico fechado."""
import sys
from pathlib import Path

import numpy as np

from examples.common.blender_visualization import render_probability_trajectory


def main() -> None:
    arguments = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    if len(arguments) != 1:
        raise SystemExit(
            "Uso: pixi run -e blender python -m "
            "examples.quantumClosedEx1.visualize_quantum_closed_blender "
            "outputDATA/AAAA_MM_DD_HH_MM_SS"
        )

    output_dir = Path(arguments[0])
    data_path = output_dir / "quantum_closed.npz"
    if not data_path.is_file():
        raise FileNotFoundError(f"Arquivo quantico nao encontrado: {data_path}")

    with np.load(data_path) as results:
        probabilities = results["probabilities"]

    blend_path, video_path = render_probability_trajectory(
        probabilities,
        output_dir,
        "quantum_closed",
        labels=("level_0", "level_1"),
    )
    print(f"Cena salva em {blend_path}; video exportado para {video_path}")


if __name__ == "__main__":
    main()
