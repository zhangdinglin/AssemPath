# AssemPath: A Reproducible Pipeline for Protein Complex Assembly Benchmarking

## Scope

Build the shared benchmark, evaluation pipeline, and reporting workflow that every later manuscript in AssemPath will reuse.

## Dataset

Tier 1 MVP benchmark of 10 complexes, scaling to a 30-complex core benchmark before publication.

## Baseline

`CombFold`

## Comparison Variants

- CombFold baseline with final-model ranking only
- CombFold plus AssemPath composite reranking
- CombFold with ensemble sizes 1, 10, and 50

## Repository-Backed Method Components

Current readiness: **7/10 (developing)**

Strongest supporting sources:
- `README.md`
- `docs/benchmark_100_complexes.md`
- `ROADMAP.md`

Relevant repository files:
- `README.md`
- `ROADMAP.md`
- `docs/benchmark_100_complexes.md`
- `configs/advanced_scoring.yaml`

## Planned Methods

- Define benchmark metadata schema, native references, and evaluation splits for 2-4 chain protein complexes.
- Reuse the advanced scoring config as the first reproducible config anchor for the reporting pipeline.
- Standardize success metrics including DockQ, TM-score, and early-step score traces.

## Immediate Gaps

- benchmarks/complexes.tsv is referenced by config but not yet instantiated in the repository.
- No end-to-end CLI exists yet for sampling, assembly, and evaluation beyond scoring design.
