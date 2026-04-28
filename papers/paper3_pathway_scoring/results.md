# AssemPath: Pathway-Aware Multi-Factor Scoring for Protein Complex Assembly Results Plan

## Current Evidence in Repository

- Readiness score: **10/10 (strong)**
- Keyword coverage: **100%**
- Total keyword hits across linked sources: **80**

Evidence inventory:
- `papers/paper3_pathway_scoring_draft.md` (draft, keyword hits=19)
- `docs/advanced_scoring.md` (docs, keyword hits=24)
- `configs/advanced_scoring.yaml` (config, keyword hits=11)
- `AssemPath/scoring/advanced_scoring.py` (code, keyword hits=15)
- `AssemPath/scoring/interface_physics.py` (code, keyword hits=0)
- `AssemPath/scoring/confidence_simple.py` (code, keyword hits=0)
- `AssemPath/scoring/ml_scoring.py` (code, keyword hits=1)
- `scripts/plot_scoring_ablation.py` (script, keyword hits=4)
- `scripts/train_ml_scoring.py` (script, keyword hits=6)

## Target Results

- Show that early AssemPathScore predicts final DockQ better than single-metric baselines.
- Run ablations to isolate the contribution of physics-aware and pathway-aware terms.
- Use the current draft as the seed manuscript for a fuller structured paper folder.

## Planned Figures

- Early-step AssemPathScore versus final DockQ
- Scoring ablation bar chart
- Failure-mode heatmap by score component

## Planned Tables

- Learned weight table
- Correlation table for each scoring variant
- Failure case examples with score decomposition

## Reproducibility Notes

- Dataset definition: Core benchmark of at least 30 complexes with early-step and final-state traces.
- Baseline: CombFold
- Reproducible config anchor: `configs/advanced_scoring.yaml`
- Generated portfolio summary: `results/paper_portfolio/summary.md`
