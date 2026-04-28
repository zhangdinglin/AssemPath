# Failure Modes of AI-Guided Protein Complex Assembly

## Scope

Use the shared benchmark and scoring traces to categorize why assembly trajectories fail and how those failures scale with complexity.

## Dataset

Full benchmark target of 100 complexes, including difficult, flexible, and transient assemblies.

## Baseline

`CombFold`

## Comparison Variants

- CombFold baseline
- CombFold plus AssemPath reranking
- Ensemble-aware and pathway-aware variants from Papers 2 and 3

## Repository-Backed Method Components

Current readiness: **8/10 (strong)**

Strongest supporting sources:
- `docs/benchmark_100_complexes.md`
- `docs/advanced_scoring.md`
- `README.md`

Relevant repository files:
- `README.md`
- `ROADMAP.md`
- `docs/benchmark_100_complexes.md`
- `docs/advanced_scoring.md`
- `configs/advanced_scoring.yaml`
- `scripts/plot_scoring_ablation.py`

## Planned Methods

- Label failure classes by missing interfaces, clashes, incorrect stoichiometry, and pathway collapse.
- Stratify error profiles by complex size, flexibility, and interface type.
- Reuse ablation outputs to explain which signals fail earliest in bad trajectories.

## Immediate Gaps

- The 100-complex benchmark is only defined at the document level and not yet instantiated.
- Runtime/scaling measurements cannot be generated from the current repository state.
