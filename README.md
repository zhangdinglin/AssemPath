# PathFold

**PathFold** is a research-oriented pipeline for predicting and analyzing protein complex assembly pathways using conformational ensembles, hierarchical assembly, and stepwise scoring.

## Core idea

CombFold focuses on assembling large protein complexes from predicted subcomplexes. PathFold focuses on the next layer of questions:

- Which conformations should be used for assembly?
- Which subcomplexes form first?
- Can stepwise scores predict final assembly success?
- When and why do hierarchical assembly pipelines fail?

## Planned research series

| Paper | Working title | Main contribution |
|---|---|---|
| Paper 1 | PathFold: a reproducible pipeline for protein complex assembly benchmarking | Software pipeline and benchmark workflow |
| Paper 2 | Conformational ensemble-guided protein complex assembly | Systematic evaluation of AF-sampling / ensemble inputs |
| Paper 3 | Predicting protein complex assembly pathways by stepwise interface scoring | Assembly order and pathway prediction |
| Paper 4 | PathFold-EM: cryo-EM guided assembly pathway modeling | Density-guided pathway refinement |
| Paper 5 | Failure modes of AI-guided protein complex assembly | Large-scale benchmark and error analysis |

## Initial module design

```text
pathfold/
  sampling/     # conformational ensemble generation wrappers
  assembly/     # CombFold / alternative assembly method interfaces
  scoring/      # DockQ, TM-score, interface energy, custom scores
  pathway/      # assembly graph, pathway search, pathway ranking
  benchmark/    # dataset construction and evaluation
  utils/        # common IO, logging, structure utilities
```

## Minimal workflow

```bash
# 1. Prepare input complex metadata
pathfold prepare --config configs/example.yaml

# 2. Generate conformational ensembles
pathfold sample --config configs/example.yaml

# 3. Build subcomplex candidates
pathfold assemble-subcomplexes --config configs/example.yaml

# 4. Infer assembly pathways
pathfold infer-pathway --config configs/example.yaml

# 5. Score and evaluate models
pathfold evaluate --config configs/example.yaml

# 6. Generate figures and manuscript-ready tables
pathfold report --config configs/example.yaml
```

## Development status

This repository is being initialized as a long-term research codebase. The first milestone is a minimal reproducible pipeline for a small 2--4 chain protein complex benchmark.

## License

To be decided.
