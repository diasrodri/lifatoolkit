# lifatoolkit

Toolkit multifisica em Python para dinamica molecular, Monte Carlo, sistemas
quanticos, fluidos e dinamica de spins.

## Instalacao

```console
python -m pip install lifatoolkit
```

Se nao houver um wheel compativel com seu sistema, a instalacao a partir do
codigo-fonte requer compiladores C e Fortran.

## Exemplo

```python
import numpy as np

from lifatoolkit import State, create

state = State(
    positions=np.random.rand(3, 20) * 5.0,
    velocities=np.zeros((3, 20)),
)
simulation = create("md", state=state, box=[5.0, 5.0, 5.0])
simulation.run(10)
print(simulation.observables())
```

## Desenvolvimento

O ambiente de desenvolvimento e gerenciado com Pixi:

```console
pixi install
pixi run test
pixi run lint
pixi run python examples/run_md.py
```

## Build e publicacao

O build gera um wheel e um source distribution. Como o backend Meson usa o
controle de versao para montar o source distribution, execute os comandos em
um checkout Git com as alteracoes da versao commitadas.

```console
pixi run build
pixi run twine check dist/*
pixi run twine upload --repository testpypi dist/*
```

Depois de validar a instalacao pelo TestPyPI, publique no PyPI:

```console
pixi run twine upload dist/*
```

Uma versao publicada nao pode ser reenviada com o mesmo numero de versao.
Para cada nova release, mantenha a versao sincronizada em `pyproject.toml`,
`meson.build` e `src/lifatoolkit/__init__.py`.

## Estrutura

- `src/lifatoolkit/core` - contratos base (`Simulation`, `State`) e registro
- `src/lifatoolkit/potentials` - potenciais de interacao
- `src/lifatoolkit/md` - dinamica molecular e integradores
- `src/lifatoolkit/mc` - Monte Carlo
- `src/lifatoolkit/quantum` - sistemas quanticos fechados e abertos
- `src/lifatoolkit/fluids` - SPH
- `src/lifatoolkit/spins` - dinamica de spins
- `src/lifatoolkit/viz` - ponte com Blender
- `src/lifatoolkit/_fortran` - codigo Fortran compilado via f2py
