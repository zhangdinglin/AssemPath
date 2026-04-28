# AssemPath 100-Complex Benchmark Design

## Goal

Build a curated benchmark of 100 protein complexes to evaluate pathway-aware assembly scoring.

## Benchmark principles

1. Native structures must be available.
2. Chain sequences must be extractable.
3. Complexes should cover different chain numbers.
4. Complexes should cover rigid, flexible, transient, and obligate assemblies.
5. Redundancy should be controlled to avoid overrepresenting homologous complexes.

## Dataset tiers

### Tier 1: MVP benchmark (10 complexes)

Purpose: pipeline debugging and preliminary figures.

- 5 dimers
- 3 trimers
- 2 tetramers

### Tier 2: Core benchmark (30 complexes)

Purpose: first manuscript and ablation studies.

- 10 dimers
- 10 trimers/tetramers
- 10 larger complexes

### Tier 3: Full benchmark (100 complexes)

Purpose: high-level manuscript.

- 30 dimers
- 30 small oligomers (3-5 chains)
- 20 medium complexes (6-10 chains)
- 20 difficult/flexible/transient complexes

## Recommended metadata table

benchmarks/complexes.tsv should contain:

complex_id	pdb_id	chains	native_pdb	fasta_dir	category	n_chains	resolution	interface_type	flexibility_label	assembly_label

## Labels

### interface_type

- obligate
- transient
- mixed
- unknown

### flexibility_label

- rigid
- moderately_flexible
- flexible
- unknown

### assembly_label

- easy
- medium
- hard

## Evaluation metrics

Reference-based:

- DockQ
- TM-score
- interface RMSD
- ligand RMSD if relevant

Unsupervised ranking:

- AssemPathScore
- AlphaFold confidence
- buried surface area
- interface energy
- contact consistency
- clash penalty
- pathway smoothness

## Required analyses

1. Overall success rate.
2. Success rate by complex size.
3. Success rate by interface type.
4. Success rate by flexibility label.
5. Early score vs final DockQ correlation.
6. Scoring ablation.
7. Failure-mode distribution.
8. Runtime and scaling analysis.

## Main paper figures

Figure 1: AssemPath workflow and benchmark composition.
Figure 2: Early AssemPathScore predicts final DockQ.
Figure 3: Scoring ablation.
Figure 4: Ensemble size vs assembly success.
Figure 5: Failure-mode heatmap.
Figure 6: Runtime and scalability.

## Minimum publishable result

The minimum high-quality result requires:

- At least 30 complexes
- At least 3 ensemble sizes
- At least 5 scoring variants
- At least one external physical score, preferably BSA or interface energy

## Full high-impact result

For a high-impact manuscript, target:

- 100 complexes
- 1, 5, 10, 20, 50 conformations
- full ablation
- early-vs-final prediction
- failure-mode analysis
- code and benchmark release after publication
