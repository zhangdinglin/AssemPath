# Failure Modes of AI-Guided Protein Complex Assembly Results Plan

## Current Evidence in Repository

- Readiness score: **8/10 (strong)**
- Keyword coverage: **100%**
- Total keyword hits across linked sources: **11**

Evidence inventory:
- `README.md` (docs, keyword hits=1)
- `ROADMAP.md` (docs, keyword hits=1)
- `docs/benchmark_100_complexes.md` (docs, keyword hits=7)
- `docs/advanced_scoring.md` (docs, keyword hits=2)
- `configs/advanced_scoring.yaml` (config, keyword hits=0)
- `scripts/plot_scoring_ablation.py` (script, keyword hits=0)

## Target Results

- Build a failure-mode atlas across the 100-complex benchmark.
- Highlight which failure modes are reduced by ensemble-aware or pathway-aware reranking.
- Close the paper series with a benchmark-oriented synthesis of the whole platform.

## Planned Figures

- Failure-mode heatmap across benchmark subsets
- Runtime and scalability curves
- Error propagation across assembly steps

## Planned Tables

- Failure-mode definitions
- Success versus failure counts by complex class
- Rescue rates from each variant family

## Reproducibility Notes

- Dataset definition: Full benchmark target of 100 complexes, including difficult, flexible, and transient assemblies.
- Baseline: CombFold
- Reproducible config anchor: `configs/advanced_scoring.yaml`
- Generated portfolio summary: `results/paper_portfolio/summary.md`
