# AssemPath-EM: Cryo-EM Guided Assembly Pathway Modeling Results Plan

## Current Evidence in Repository

- Readiness score: **6/10 (developing)**
- Keyword coverage: **100%**
- Total keyword hits across linked sources: **40**

Evidence inventory:
- `README.md` (docs, keyword hits=31)
- `ROADMAP.md` (docs, keyword hits=9)

## Target Results

- Compare assembly ranking with and without cryo-EM constraints.
- Report when density information rescues trajectories that fail under structure-only scoring.
- Position the paper as a forward extension once density-processing utilities are added.

## Planned Figures

- Density-guided reranking workflow
- Example trajectory improved by density constraints
- Density-fit score versus final DockQ

## Planned Tables

- Cryo-EM benchmark subset summary
- Improvement table versus structure-only baseline
- Failure cases where density does not help

## Reproducibility Notes

- Dataset definition: Cryo-EM subset of the benchmark with native structures and matched density maps.
- Baseline: CombFold
- Reproducible config anchor: `configs/advanced_scoring.yaml`
- Generated portfolio summary: `results/paper_portfolio/summary.md`
