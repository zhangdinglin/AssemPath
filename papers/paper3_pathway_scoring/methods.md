# AssemPath: Pathway-Aware Multi-Factor Scoring for Protein Complex Assembly

## Scope

Turn intermediate assembly states into predictive signals by combining confidence, interface physics, and pathway smoothness.

## Dataset

Core benchmark of at least 30 complexes with early-step and final-state traces.

## Baseline

`CombFold`

## Comparison Variants

- Confidence-only ranking
- Confidence plus energy and buried surface area
- Full AssemPath composite score with pathway smoothness

## Repository-Backed Method Components

Current readiness: **10/10 (strong)**

Strongest supporting sources:
- `docs/advanced_scoring.md`
- `papers/paper3_pathway_scoring_draft.md`
- `AssemPath/scoring/advanced_scoring.py`

Relevant repository files:
- `papers/paper3_pathway_scoring_draft.md`
- `docs/advanced_scoring.md`
- `configs/advanced_scoring.yaml`
- `AssemPath/scoring/advanced_scoring.py`
- `AssemPath/scoring/interface_physics.py`
- `AssemPath/scoring/confidence_simple.py`
- `AssemPath/scoring/ml_scoring.py`
- `scripts/plot_scoring_ablation.py`
- `scripts/train_ml_scoring.py`

## Planned Methods

- Formalize the composite AssemPathScore with confidence, buried surface area, interface energy, clash, and pathway smoothness.
- Evaluate how early-step scores correlate with final DockQ and whether they can rerank trajectories.
- Compare hand-tuned weights with learned weights from ridge regression.

## Immediate Gaps

- The current scoring code still contains placeholder random feature estimators.
- No real results/features.tsv artifact exists yet for ML-based scoring.
