# Conformational Ensemble-Guided Protein Complex Assembly

## Scope

Quantify how conformational diversity changes assembly success and interface recovery across small and medium complexes.

## Dataset

Core benchmark of at least 30 complexes, stratified by rigidity and interface type.

## Baseline

`CombFold`

## Comparison Variants

- Single-structure CombFold baseline
- CombFold with ensemble sizes 5, 10, and 50
- Ensemble-aware reranking with contact consistency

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
- `docs/advanced_scoring.md`
- `configs/advanced_scoring.yaml`

## Planned Methods

- Generate multiple conformations per chain and propagate them into subcomplex assembly.
- Measure ensemble-size effects on assembly success, interface quality, and pathway stability.
- Use contact consistency as the bridge between sampling diversity and downstream scoring.

## Immediate Gaps

- No sampling module is implemented yet under AssemPath/.
- The current repository only contains scoring hooks, not ensemble-generation code.
