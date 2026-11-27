# Graph Report - lifatoolkit  (2026-11-27)

## Corpus Check
- Corpus is ~2,201 words - fits in a single context window. You may not need a graph.

## Summary
- 155 nodes · 304 edges · 15 communities (6 shown, 9 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 29 edges (avg confidence: 0.89)
- Token usage: unavailable (the semantic extraction tool did not report token counts)

## Graph Health
- Warning: diagnostics found 25 dangling-endpoint edges, 1 self-loop, 26 directed endpoint-pair collapses, and 27 undirected endpoint-pair collapses.
- Callflow: 33 directed `calls` edges; 0 dangling call edges.

## Community Hubs (Navigation)
- State and Metropolis Core
- Potential and Interactions
- Simulation and Quantum Systems
- Registry and Tests
- Package Structure and Build
- Molecular Dynamics Integration
- Blender Visualization
- Smoothed Particle Hydrodynamics
- Wang-Landau Sampling
- Heisenberg Spin Dynamics
- Core Factory Contracts
- Blender Visualization Concepts
- Release and Index Publishing
- Toolkit Concept

## God Nodes (most connected - your core abstractions)
1. `State` - 45 edges
2. `Simulation` - 27 edges
3. `lifatoolkit` - 16 edges
4. `LennardJones` - 14 edges
5. `Integrator` - 11 edges
6. `MolecularDynamics` - 9 edges
7. `Potential` - 9 edges
8. `SPH` - 8 edges
9. `WangLandau` - 8 edges
10. `VelocityVerlet` - 8 edges

## Surprising Connections (you probably didn't know these)
- `test_available_not_empty()` --calls--> `available()`  [INFERRED]
  tests/test_registry.py → src/lifatoolkit/core/registry.py
- `test_md_runs()` --calls--> `State`  [INFERRED]
  tests/test_registry.py → src/lifatoolkit/core/base.py
- `test_create_unknown_raises()` --calls--> `create()`  [INFERRED]
  tests/test_registry.py → src/lifatoolkit/core/registry.py
- `test_md_runs()` --calls--> `create()`  [INFERRED]
  tests/test_registry.py → src/lifatoolkit/core/registry.py
- `_load()` --uses--> `Simulation`  [INFERRED]
  src/lifatoolkit/core/registry.py → src/lifatoolkit/core/base.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Basic Molecular Dynamics Example Flow** — lifatoolkit_readme_state, lifatoolkit_readme_create, lifatoolkit_readme_md, lifatoolkit_readme_simulation [INFERRED 0.95]
- **lifatoolkit Domain Architecture** — lifatoolkit_readme_core_contracts, lifatoolkit_readme_potentials, lifatoolkit_readme_md, lifatoolkit_readme_mc, lifatoolkit_readme_quantum, lifatoolkit_readme_fluids_module, lifatoolkit_readme_spins, lifatoolkit_readme_viz, lifatoolkit_readme_fortran [EXTRACTED 1.00]
- **Build Validation and Publication Flow** — lifatoolkit_readme_meson, lifatoolkit_readme_pixi, lifatoolkit_readme_testpypi, lifatoolkit_readme_pypi [EXTRACTED 1.00]

## Communities (15 total, 9 thin omitted)

### Community 0 - "State and Metropolis Core"
Cohesion: 0.17
Nodes (3): State, Metropolis, LennardJones

### Community 2 - "Simulation and Quantum Systems"
Cohesion: 0.14
Nodes (3): Simulation, QuantumClosed, QuantumOpen

### Community 3 - "Registry and Tests"
Cohesion: 0.19
Nodes (7): available(), create(), _load(), reload(), test_available_not_empty(), test_create_unknown_raises(), test_md_runs()

### Community 4 - "Package Structure and Build"
Cohesion: 0.14
Nodes (9): Fluids Module, lifatoolkit, MC Module, MD Module, Meson, Pixi, Python, Quantum Module (+1 more)

### Community 5 - "Molecular Dynamics Integration"
Cohesion: 0.25
Nodes (4): MolecularDynamics, Integrator, Langevin, VelocityVerlet

### Community 10 - "Core Factory Contracts"
Cohesion: 1.00
Nodes (3): create, Simulation, State

## Ambiguous Edges - Review These
- `Quantum Systems` → `Spin Dynamics`  [AMBIGUOUS]
  README.md · relation: semantically_similar_to

## Knowledge Gaps
- **13 isolated node(s):** `lifatoolkit`, `Python`, `Pixi`, `Meson`, `TestPyPI` (+8 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 64 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Simulation` connect `Simulation and Quantum Systems` to `State and Metropolis Core`, `Potential and Interactions`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **What connects `lifatoolkit`, `Python`, `Pixi` to the rest of the system?**
  _13 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Potential and Interactions` be split into smaller, more focused modules?**
  _Cohesion score 0.14736842105263157 - nodes in this community are weakly interconnected._
- **Why does `LennardJones` connect `State and Metropolis Core` to `Potential and Interactions`?**
  _High betweenness centrality (0.005) - this node is a cross-community bridge._
- **Should `Simulation and Quantum Systems` be split into smaller, more focused modules?**
  _Cohesion score 0.14035087719298245 - nodes in this community are weakly interconnected._
- **Why does `Potential` connect `Potential and Interactions` to `State and Metropolis Core`?**
  _High betweenness centrality (0.003) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Quantum Systems` and `Spin Dynamics`?**
  _Edge tagged AMBIGUOUS (relation: semantically_similar_to) - confidence is low._