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
pixi run python examples/run_md.py
pixi install -e blender
pixi run -e blender python examples/visualize_md_blender.py outputDATA/AAAA_MM_DD_HH_MM_SS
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

O exemplo executa 1000 tentativas de movimento para as mesmas 10 particulas do
exemplo MD e amostra as configuracoes de 10 em 10 tentativas (incluindo os
passos 0 e 1000).
Energia, energia por particula, taxa de aceitacao e configuracoes sao salvas em
`mc_metropolis.npz` dentro da pasta de saida da simulacao:

```console
pixi run python examples/run_mc_metropolis.py
pixi run -e blender python examples/visualize_mc_blender.py outputDATA/AAAA_MM_DD_HH_MM_SS
```

Use no segundo comando a pasta impressa pelo primeiro. O Blender salva a cena e
o video MP4 nessa mesma pasta. Para explorar graficos, histograma de energia,
estimativa de calor especifico e configuracao final, abra
`examples/analyze_mc_metropolis.ipynb` com o kernel Python do ambiente Pixi.

## Desenvolvimento

O ambiente de desenvolvimento e gerenciado com Pixi:

```console
pixi install
pixi run test
pixi run lint
pixi run python examples/run_md.py
```

## Build e publicacao

O build gera um wheel manylinux2014 e um source distribution. O wheel e
reparado com `auditwheel` para que o tag de plataforma seja aceito pelo PyPI.
Como o backend Meson usa o controle de versao para montar o source
distribution, execute os comandos em um checkout Git com as alteracoes da
versao commitadas.

```console
pixi run build
pixi run twine check dist/lifatoolkit-0.1.2*
pixi run twine upload --repository testpypi dist/lifatoolkit-0.1.2*
```

Depois de validar a instalacao pelo TestPyPI, publique no PyPI:

```console
pixi run twine upload dist/lifatoolkit-0.1.2*
```

Uma versao publicada nao pode ser reenviada com o mesmo numero de versao.
Para cada nova release, mantenha a versao sincronizada em `pyproject.toml`,
`meson.build` e `src/lifatoolkit/__init__.py`, e troque `0.1.2` nos comandos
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
