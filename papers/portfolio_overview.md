# AssemPath Multi-Paper Portfolio

## Paper 1: AssemPath: A Reproducible Pipeline for Protein Complex Assembly Benchmarking

- Theme: Build the shared benchmark, evaluation pipeline, and reporting workflow that every later manuscript in AssemPath will reuse.
- Dataset: Tier 1 MVP benchmark of 10 complexes, scaling to a 30-complex core benchmark before publication.
- Baseline: CombFold
- Variants: CombFold baseline with final-model ranking only, CombFold plus AssemPath composite reranking, CombFold with ensemble sizes 1, 10, and 50
- Readiness: 7/10 (developing)
- Key sources: README.md, docs/benchmark_100_complexes.md, ROADMAP.md

## Paper 2: Conformational Ensemble-Guided Protein Complex Assembly

- Theme: Quantify how conformational diversity changes assembly success and interface recovery across small and medium complexes.
- Dataset: Core benchmark of at least 30 complexes, stratified by rigidity and interface type.
- Baseline: CombFold
- Variants: Single-structure CombFold baseline, CombFold with ensemble sizes 5, 10, and 50, Ensemble-aware reranking with contact consistency
- Readiness: 7/10 (developing)
- Key sources: README.md, docs/benchmark_100_complexes.md, ROADMAP.md

## Paper 3: AssemPath: Pathway-Aware Multi-Factor Scoring for Protein Complex Assembly

- Theme: Turn intermediate assembly states into predictive signals by combining confidence, interface physics, and pathway smoothness.
- Dataset: Core benchmark of at least 30 complexes with early-step and final-state traces.
- Baseline: CombFold
- Variants: Confidence-only ranking, Confidence plus energy and buried surface area, Full AssemPath composite score with pathway smoothness
- Readiness: 10/10 (strong)
- Key sources: docs/advanced_scoring.md, papers/paper3_pathway_scoring_draft.md, AssemPath/scoring/advanced_scoring.py

## Paper 4: AssemPath-EM: Cryo-EM Guided Assembly Pathway Modeling

- Theme: Extend assembly-pathway ranking with density-derived constraints so that low-resolution cryo-EM evidence can steer pathway search.
- Dataset: Cryo-EM subset of the benchmark with native structures and matched density maps.
- Baseline: CombFold
- Variants: CombFold baseline without density, Density-guided pathway reranking, Density plus AssemPath composite score
- Readiness: 6/10 (developing)
- Key sources: README.md, ROADMAP.md

## Paper 5: Failure Modes of AI-Guided Protein Complex Assembly

- Theme: Use the shared benchmark and scoring traces to categorize why assembly trajectories fail and how those failures scale with complexity.
- Dataset: Full benchmark target of 100 complexes, including difficult, flexible, and transient assemblies.
- Baseline: CombFold
- Variants: CombFold baseline, CombFold plus AssemPath reranking, Ensemble-aware and pathway-aware variants from Papers 2 and 3
- Readiness: 8/10 (strong)
- Key sources: docs/benchmark_100_complexes.md, docs/advanced_scoring.md, README.md
