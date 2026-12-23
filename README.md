# lifatoolkit

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25570535.svg)](https://doi.org/10.5281/zenodo.25570535)

Toolkit multifisica em Python para dinamica molecular, Monte Carlo, sistemas
quanticos, fluidos e dinamica de spins.

## Instalacao

```console
python -m pip install lifatoolkit
```

Se nao houver um wheel compativel com seu sistema, a instalacao a partir do
codigo-fonte requer compiladores C e Fortran.

## Videos dos exemplos

Videos curtos dos exemplos basicos ficam em [`examples/videos`](examples/videos):

- [Dinâmica molecular](examples/videos/md_simulation.mp4)
- [Monte Carlo Metropolis](examples/videos/mc_metropolis.mp4)
- [Dinâmica de spins LLG](examples/videos/heisenberg_spins.mp4)
- [SPH de fluidos](examples/videos/sph_grid.mp4)
- [Sistema quantico fechado](examples/videos/quantum_closed.mp4)
- [Sistema quantico aberto](examples/videos/quantum_open.mp4)

Os scripts correspondentes e os notebooks de analise ficam em `examples`.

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
print(f"Arquivos desta execucao: {simulation.output_dir}")
```

Ao iniciar `run()`, o toolkit cria `outputDATA/AAAA_MM_DD_HH_MM_SS` no
diretorio atual e disponibiliza o caminho em `simulation.output_dir`. Chamadas
adicionais a `run()` no mesmo objeto reutilizam a pasta; se duas simulacoes
comecarem no mesmo segundo, a segunda recebe um sufixo numerico. A pasta e
criada automaticamente, mas cada simulacao/exemplo e responsavel pelos arquivos
que grava nela.

### Exemplo de MD com visualizacao no Blender

O exemplo executa uma simulacao com 10 particulas e grava a trajetoria, a cena
`md_simulation.blend` e o video `md_simulation.mp4` na pasta daquela execucao.
Execute os comandos a partir da raiz do projeto. O ambiente `blender` do Pixi
instala o modulo `bpy` em um ambiente isolado com Python 3.11:

```console
pixi run python -m examples.mdEx1.run_md
pixi install -e blender
pixi run -e blender python -m examples.mdEx1.visualize_md_blender outputDATA/AAAA_MM_DD_HH_MM_SS
```

Use no ultimo comando o caminho `outputDATA/...` impresso pelo primeiro comando.
O primeiro comando gera a trajetoria com o ambiente padrao. Os seguintes usam
`bpy` para criar a cena e renderizar o video em MP4.

**Observacao:** esse ambiente nao instala a interface grafica do Blender. Abra
`md_simulation.blend` com o Blender desktop para visualizar ou renderizar a
animacao.

As particulas recebem massa e tipo pelo estado (`masses` e `types`). Massas
omitidas nos estados existentes continuam equivalendo a massa unitaria.

### Exemplo de Monte Carlo Metropolis

O exemplo executa as tentativas definidas por `MC_STEPS` para as mesmas 10
particulas do exemplo MD e amostra as configuracoes de 10 em 10 tentativas,
incluindo o passo inicial.
Energia, energia por particula, taxa de aceitacao e configuracoes sao salvas em
`mc_metropolis.npz` dentro da pasta de saida da simulacao:

```console
pixi run python -m examples.mcEx1.run_mc_metropolis
pixi run -e blender python -m examples.mcEx1.visualize_mc_blender outputDATA/AAAA_MM_DD_HH_MM_SS
```

Use no segundo comando a pasta impressa pelo primeiro. O Blender salva a cena e
o video MP4 nessa mesma pasta. Para explorar graficos, histograma de energia,
estimativa de calor especifico e configuracao final, abra
`examples/mcEx1/analyze_mc_metropolis.ipynb` com o kernel Python do ambiente Pixi.

### Exemplo de dinamica de spins LLG em rede quadrada

O exemplo `spinsEx1` simula 64 spins em uma rede quadrada periodica 8 x 8 com
dissipacao de Gilbert (`alpha=0.2`). A equacao LLG
`dS/dt = -gamma/(1+alpha^2) * (S x H_eff + alpha * (S x (S x H_eff)))`
e integrada por um RK4 separado em `src/lifatoolkit/spins/integrators.py`.
Snapshots, energia e magnetizacao ficam em `heisenberg_spins.npz`; o notebook
analisa as series temporais e o visualizador Blender gera uma cena com setas e
um video MP4.

```console
pixi run python -m examples.spinsEx1.run_spins_heisenberg
pixi run -e blender python -m examples.spinsEx1.visualize_spins_blender outputDATA/AAAA_MM_DD_HH_MM_SS
```

Use no segundo comando a pasta impressa pelo primeiro. Para analisar os dados,
abra `examples/spinsEx1/analyze_spins.ipynb` com o kernel Python do ambiente
Pixi.

### Exemplo SPH de fluidos

O exemplo `fluidsEx1` simula 64 particulas em um escoamento bidimensional.
Salva snapshots e densidades em `sph_grid.npz`; o notebook plota a densidade e
a configuracao final, e o Blender cria uma cena e um MP4.

```console
pixi run python -m examples.fluidsEx1.run_sph
pixi run -e blender python -m examples.fluidsEx1.visualize_sph_blender outputDATA/AAAA_MM_DD_HH_MM_SS
```

### Exemplos de sistemas quanticos

`quantumClosedEx1` demonstra oscilacoes coerentes de dois niveis e
`quantumOpenEx1` combina a evolucao coerente com decaimento de amplitude. Cada
execucao salva os estados/matrizes e observaveis em seu proprio `.npz`; os
notebooks analisam probabilidades, energia, traco e pureza. Os visualizadores
Blender exportam uma cena animada e MP4 com as populacoes dos niveis.

```console
pixi run python -m examples.quantumClosedEx1.run_quantum_closed
pixi run -e blender python -m examples.quantumClosedEx1.visualize_quantum_closed_blender outputDATA/AAAA_MM_DD_HH_MM_SS

pixi run python -m examples.quantumOpenEx1.run_quantum_open
pixi run -e blender python -m examples.quantumOpenEx1.visualize_quantum_open_blender outputDATA/AAAA_MM_DD_HH_MM_SS
```

Para cada visualizador, use a pasta `outputDATA/...` impressa pelo comando de
simulacao correspondente. Analise os resultados abrindo `analyze_spins.ipynb`,
`analyze_sph.ipynb`, `analyze_quantum_closed.ipynb` ou
`analyze_quantum_open.ipynb` com o kernel Python do ambiente Pixi.

Os exemplos ficam separados por simulacao em `examples/mdEx1`, `examples/mcEx1`,
`examples/spinsEx1`, `examples/fluidsEx1`, `examples/quantumClosedEx1` e
`examples/quantumOpenEx1`. O codigo Blender compartilhado fica em
`examples/common`.

## Desenvolvimento

O ambiente de desenvolvimento e gerenciado com Pixi:

```console
pixi install
pixi run test
pixi run lint
pixi run python -m examples.mdEx1.run_md
```

## Build e publicacao

O build gera um wheel manylinux2014 e um source distribution. O wheel e
reparado com `auditwheel` para que o tag de plataforma seja aceito pelo PyPI.
Como o backend Meson usa o controle de versao para montar o source
distribution, execute os comandos em um checkout Git com as alteracoes da
versao commitadas.

```console
pixi run build
pixi run twine check dist/lifatoolkit-0.1.4*
pixi run twine upload --repository testpypi dist/lifatoolkit-0.1.4*
```

Depois de validar a instalacao pelo TestPyPI, publique no PyPI:

```console
pixi run twine upload dist/lifatoolkit-0.1.4*
```

Uma versao publicada nao pode ser reenviada com o mesmo numero de versao.
Para cada nova release, mantenha a versao sincronizada em `pyproject.toml`,
`meson.build` e `src/lifatoolkit/__init__.py`, e troque `0.1.4` nos comandos
acima pela versao da release.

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
