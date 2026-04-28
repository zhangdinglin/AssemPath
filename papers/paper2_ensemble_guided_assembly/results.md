# Conformational Ensemble-Guided Protein Complex Assembly Results Plan

## Current Evidence in Repository

- Readiness score: **7/10 (developing)**
- Keyword coverage: **100%**
- Total keyword hits across linked sources: **36**

Evidence inventory:
- `README.md` (docs, keyword hits=13)
- `ROADMAP.md` (docs, keyword hits=5)
- `docs/benchmark_100_complexes.md` (docs, keyword hits=12)
- `docs/advanced_scoring.md` (docs, keyword hits=5)
- `configs/advanced_scoring.yaml` (config, keyword hits=1)

## Target Results

- Compare success rates as a function of ensemble size and complex flexibility label.
- Identify complex classes that benefit most from ensemble-aware assembly.
- Connect ensemble consistency to early score improvements and final DockQ.

## Planned Figures

- Ensemble size versus success rate
- Flexible versus rigid complex gains from ensemble-aware assembly
- Contact consistency versus final DockQ

## Planned Tables

- Ensemble size ablation table
- Category-specific gain table
- Complexes with largest ensemble benefit

## Reproducibility Notes

- Dataset definition: Core benchmark of at least 30 complexes, stratified by rigidity and interface type.
- Baseline: CombFold
- Reproducible config anchor: `configs/advanced_scoring.yaml`
- Generated portfolio summary: `results/paper_portfolio/summary.md`
