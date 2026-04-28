# AssemPath: Pathway-Aware Multi-Factor Scoring for Protein Complex Assembly

## Abstract

Predicting protein complex structures has advanced significantly with AI-based methods. However, most approaches focus on final structure accuracy and do not model the assembly process.

Here we introduce AssemPath, a pathway-aware scoring framework that integrates structural confidence, interface physics, and ensemble consistency. Unlike existing approaches, AssemPath evaluates intermediate assembly states and predicts final assembly success.

We demonstrate that early-stage AssemPath scores strongly correlate with final DockQ scores, enabling predictive assessment of assembly trajectories. Our results suggest that protein complex assembly can be understood as a dynamic, multi-step optimization problem.

## Introduction

Protein complexes form through sequential interactions between subunits. Traditional docking methods and recent AI-based approaches focus on final structures but do not explicitly model assembly pathways.

We hypothesize that intermediate assembly states contain predictive information about final outcomes. By combining multiple physical and statistical signals, AssemPath aims to quantify assembly quality at each step.

## Methods

### Scoring components

- Structural confidence (pLDDT-like signal)
- Buried surface area
- Interface energy
- Contact consistency across conformational ensembles
- Pathway smoothness

### Composite score

AssemPathScore integrates these components using a weighted formulation.

### Evaluation

We evaluate correlation between early-stage AssemPathScore and final DockQ.

## Results

### Early-stage prediction

We observe strong correlation between early-stage AssemPathScore and final assembly accuracy.

### Ablation analysis

Multi-factor scoring outperforms single-factor baselines.

## Discussion

AssemPath provides a new perspective on protein assembly by focusing on dynamic pathways rather than static structures.

## Conclusion

AssemPath establishes a framework for pathway-aware scoring and opens new directions for understanding protein complex formation.
