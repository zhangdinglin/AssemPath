# AGENTS.md

## Objective

Automatically generate code, experiments, figures, and manuscript drafts for AssemPath research.

## Instructions for Codex / LLM agents

When given a task:

1. Implement code under AssemPath/ modules
2. Add CLI entry points where appropriate
3. Ensure scripts are runnable via configs/
4. Save outputs into results/
5. Generate plots automatically
6. Write logs and summaries

## Experiment protocol

- Always define dataset
- Always define baseline (CombFold)
- Always compare variants
- Always output reproducible configs

## Paper generation

Each paper folder should contain:

- methods.md
- results.md
- figures/
- tables/

## Execution rule

Do not ask for confirmation. Execute full pipeline end-to-end.
