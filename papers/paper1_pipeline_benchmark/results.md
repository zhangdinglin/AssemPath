# AssemPath: A Reproducible Pipeline for Protein Complex Assembly Benchmarking Results Plan

## Current Evidence in Repository

- Readiness score: **7/10 (developing)**
- Keyword coverage: **100%**
- Total keyword hits across linked sources: **40**

Evidence inventory:
- `README.md` (docs, keyword hits=15)
- `ROADMAP.md` (docs, keyword hits=7)
- `docs/benchmark_100_complexes.md` (docs, keyword hits=13)
- `configs/advanced_scoring.yaml` (config, keyword hits=5)

## Target Results

- Present benchmark composition and per-size success rates for the CombFold baseline.
- Show that the reporting pipeline can regenerate summary tables and figures from config-driven runs.
- Use the paper as the foundation release that later ensemble and pathway papers cite.

## Planned Figures

- Workflow schematic from ensemble generation to reporting
- Benchmark composition by complex size and interface type
- Baseline success rate by complex category

## Planned Tables

- Benchmark metadata table
- Runtime and reproducibility checklist
- Evaluation metrics definition table

## Reproducibility Notes

- Dataset definition: Tier 1 MVP benchmark of 10 complexes, scaling to a 30-complex core benchmark before publication.
- Baseline: CombFold
- Reproducible config anchor: `configs/advanced_scoring.yaml`
- Generated portfolio summary: `results/paper_portfolio/summary.md`
