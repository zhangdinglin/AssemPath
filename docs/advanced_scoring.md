# Advanced Scoring Design for AssemPath

## Goal

AssemPath scoring should not only evaluate final models, but also rank intermediate assembly states and predict whether an assembly trajectory is likely to succeed.

## Score components

For each model or intermediate assembly state, compute:

1. DockQ-v2 score when native reference is available
2. Interface confidence score from predicted structures, such as ipTM/pTM/pLDDT/PAE-derived interface confidence when available
3. Interface energy score from Rosetta InterfaceAnalyzer or FoldX AnalyseComplex
4. Buried solvent accessible surface area (buried SASA / BSA)
5. Contact-map consistency across conformational ensemble members
6. Clash penalty
7. Stoichiometry and topology consistency penalty
8. Pathway smoothness score across assembly steps

## Composite score

AssemPathScore =
    w1 * normalized_interface_confidence
  + w2 * normalized_buried_area
  + w3 * normalized_contact_consistency
  - w4 * normalized_interface_energy
  - w5 * clash_penalty
  - w6 * topology_penalty
  + w7 * pathway_smoothness

DockQ is used as evaluation target, not as the primary unsupervised score when native structures are unavailable.

## Key research hypothesis

Early-stage composite scores can predict final assembly success.

## Paper-level figures

1. Composite score vs final DockQ
2. Early-stage score vs final DockQ
3. Ablation of score components
4. Failure-mode heatmap
5. Ensemble consistency vs assembly success

## Ablation design

- confidence only
- confidence + energy
- confidence + BSA
- confidence + BSA + clash
- full AssemPathScore

## Expected contribution

Compared with pipelines that rank final structures only, AssemPath introduces pathway-aware, multi-evidence scoring for interpretable protein complex assembly.
