# AssemPath-EM: Cryo-EM Guided Assembly Pathway Modeling

## Scope

Extend assembly-pathway ranking with density-derived constraints so that low-resolution cryo-EM evidence can steer pathway search.

## Dataset

Cryo-EM subset of the benchmark with native structures and matched density maps.

## Baseline

`CombFold`

## Comparison Variants

- CombFold baseline without density
- Density-guided pathway reranking
- Density plus AssemPath composite score

## Repository-Backed Method Components

Current readiness: **6/10 (developing)**

Strongest supporting sources:
- `README.md`
- `ROADMAP.md`

Relevant repository files:
- `README.md`
- `ROADMAP.md`

## Planned Methods

- Introduce density overlap or fitting scores as additional pathway-ranking terms.
- Benchmark whether density information resolves ambiguous intermediate states.
- Reuse the same core benchmark logic so this paper remains comparable to Papers 1-3.

## Immediate Gaps

- No cryo-EM parsing, fitting, or scoring code exists in the current repository.
- The repository has only conceptual references to this paper so far.
