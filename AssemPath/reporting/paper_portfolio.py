from __future__ import annotations

import argparse
import json
import logging
from collections import Counter
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import yaml


TEXT_SUFFIXES = {".md", ".py", ".yaml", ".yml", ".txt", ".tsv"}
CATEGORY_ORDER = ["code", "docs", "config", "script", "draft", "other"]


@dataclass
class SourceRecord:
    path: str
    category: str
    exists: bool
    keyword_hits: dict[str, int]
    total_keyword_hits: int


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Organize AssemPath manuscript assets into paper folders and results summaries."
    )
    parser.add_argument("--config", required=True, help="YAML config for the paper portfolio.")
    parser.add_argument(
        "--skip-plots",
        action="store_true",
        help="Skip matplotlib figure generation.",
    )
    return parser.parse_args()


def load_config(config_path: Path) -> dict[str, Any]:
    with config_path.open() as handle:
        return yaml.safe_load(handle)


def classify_path(path: Path) -> str:
    path_str = path.as_posix()
    if path_str.startswith("AssemPath/"):
        return "code"
    if path_str.startswith("configs/"):
        return "config"
    if path_str.startswith("scripts/"):
        return "script"
    if path_str.startswith("papers/"):
        return "draft"
    if path.suffix in {".md", ".txt"}:
        return "docs"
    return "other"


def count_keywords(text: str, keywords: list[str]) -> dict[str, int]:
    normalized = text.lower()
    return {keyword: normalized.count(keyword.lower()) for keyword in keywords}


def read_text_if_available(path: Path) -> str:
    if not path.exists() or path.suffix not in TEXT_SUFFIXES:
        return ""
    return path.read_text(encoding="utf-8", errors="ignore")


def scan_sources(repo_root: Path, source_files: list[str], keywords: list[str]) -> list[SourceRecord]:
    records: list[SourceRecord] = []
    for source in source_files:
        rel_path = Path(source)
        abs_path = repo_root / rel_path
        text = read_text_if_available(abs_path)
        keyword_hits = count_keywords(text, keywords) if text else {keyword: 0 for keyword in keywords}
        records.append(
            SourceRecord(
                path=rel_path.as_posix(),
                category=classify_path(rel_path),
                exists=abs_path.exists(),
                keyword_hits=keyword_hits,
                total_keyword_hits=sum(keyword_hits.values()),
            )
        )
    return records


def repo_snapshot(repo_root: Path) -> dict[str, int]:
    counts = Counter()
    for path in repo_root.rglob("*"):
        if not path.is_file():
            continue
        rel_path = path.relative_to(repo_root)
        counts[classify_path(rel_path)] += 1
    return dict(counts)


def compute_readiness(paper: dict[str, Any], records: list[SourceRecord]) -> dict[str, Any]:
    category_counts = Counter(record.category for record in records if record.exists)
    total_keywords = sum(record.total_keyword_hits for record in records)
    covered_keywords = set()
    for record in records:
        covered_keywords.update(keyword for keyword, hits in record.keyword_hits.items() if hits > 0)
    keyword_target = len(paper.get("keywords", []))
    keyword_coverage = (len(covered_keywords) / keyword_target) if keyword_target else 0.0

    checklist = {
        "has_code": category_counts["code"] > 0,
        "has_docs": category_counts["docs"] + category_counts["draft"] > 0,
        "has_config": category_counts["config"] > 0,
        "has_script": category_counts["script"] > 0,
        "has_draft": category_counts["draft"] > 0,
        "dataset_defined": bool(paper.get("dataset")),
        "baseline_defined": bool(paper.get("baseline")),
        "variants_defined": bool(paper.get("variants")),
        "keyword_support": keyword_coverage >= 0.5,
    }

    score = 0
    score += 2 if checklist["has_code"] else 0
    score += 2 if checklist["has_docs"] else 0
    score += 1 if checklist["has_config"] else 0
    score += 1 if checklist["has_script"] else 0
    score += 1 if checklist["has_draft"] else 0
    score += 1 if checklist["dataset_defined"] else 0
    score += 1 if checklist["baseline_defined"] else 0
    score += 1 if checklist["variants_defined"] else 0
    score += 1 if checklist["keyword_support"] else 0

    if score >= 8:
        level = "strong"
    elif score >= 6:
        level = "developing"
    elif score >= 4:
        level = "early"
    else:
        level = "speculative"

    strongest_sources = sorted(
        [record for record in records if record.exists],
        key=lambda record: (-record.total_keyword_hits, record.path),
    )[:3]

    return {
        "score": min(score, 10),
        "level": level,
        "category_counts": {category: category_counts.get(category, 0) for category in CATEGORY_ORDER},
        "total_keyword_hits": total_keywords,
        "keyword_coverage": keyword_coverage,
        "strongest_sources": [record.path for record in strongest_sources],
        "checklist": checklist,
    }


def render_methods_markdown(
    paper: dict[str, Any],
    paper_dir: Path,
    readiness: dict[str, Any],
    records: list[SourceRecord],
) -> str:
    source_list = "\n".join(f"- `{record.path}`" for record in records if record.exists) or "- None yet"
    methods_points = "\n".join(f"- {point}" for point in paper.get("methods_points", []))
    variant_lines = "\n".join(f"- {variant}" for variant in paper.get("variants", []))
    blockers = "\n".join(f"- {point}" for point in paper.get("blockers", []))
    strongest = "\n".join(f"- `{path}`" for path in readiness["strongest_sources"]) or "- None yet"

    return f"""# {paper['title']}

## Scope

{paper['theme']}

## Dataset

{paper['dataset']}

## Baseline

`{paper['baseline']}`

## Comparison Variants

{variant_lines}

## Repository-Backed Method Components

Current readiness: **{readiness['score']}/10 ({readiness['level']})**

Strongest supporting sources:
{strongest}

Relevant repository files:
{source_list}

## Planned Methods

{methods_points}

## Immediate Gaps

{blockers}
"""


def render_results_markdown(
    paper: dict[str, Any],
    readiness: dict[str, Any],
    records: list[SourceRecord],
) -> str:
    evidence_lines = "\n".join(
        f"- `{record.path}` ({record.category}, keyword hits={record.total_keyword_hits})"
        for record in records
        if record.exists
    ) or "- None yet"
    results_points = "\n".join(f"- {point}" for point in paper.get("results_points", []))
    figure_lines = "\n".join(f"- {item}" for item in paper.get("figures", []))
    table_lines = "\n".join(f"- {item}" for item in paper.get("tables", []))

    return f"""# {paper['title']} Results Plan

## Current Evidence in Repository

- Readiness score: **{readiness['score']}/10 ({readiness['level']})**
- Keyword coverage: **{readiness['keyword_coverage']:.0%}**
- Total keyword hits across linked sources: **{readiness['total_keyword_hits']}**

Evidence inventory:
{evidence_lines}

## Target Results

{results_points}

## Planned Figures

{figure_lines}

## Planned Tables

{table_lines}

## Reproducibility Notes

- Dataset definition: {paper['dataset']}
- Baseline: {paper['baseline']}
- Reproducible config anchor: `{paper['config_anchor']}`
- Generated portfolio summary: `results/paper_portfolio/summary.md`
"""


def render_folder_index(title: str, items: list[str]) -> str:
    lines = "\n".join(f"- {item}" for item in items) or "- Placeholder"
    return f"# {title}\n\n{lines}\n"


def markdown_table(rows: list[dict[str, Any]]) -> str:
    header = "| Paper | Score | Level | Key Sources |"
    divider = "|---|---:|---|---|"
    body = []
    for row in rows:
        key_sources = ", ".join(f"`{item}`" for item in row["strongest_sources"]) or "n/a"
        body.append(
            f"| {row['short_name']} | {row['score']} | {row['level']} | {key_sources} |"
        )
    return "\n".join([header, divider, *body])


def render_portfolio_summary(
    config: dict[str, Any],
    repo_counts: dict[str, int],
    paper_rows: list[dict[str, Any]],
) -> str:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    priorities = "\n".join(
        f"{idx + 1}. **{row['title']}** ({row['score']}/10, {row['level']})"
        for idx, row in enumerate(sorted(paper_rows, key=lambda row: (-row["score"], row["paper_id"])))
    )
    repo_lines = "\n".join(
        f"- {category}: {repo_counts.get(category, 0)}"
        for category in CATEGORY_ORDER
    )
    return f"""# AssemPath Paper Portfolio Summary

Generated at: `{timestamp}`

## Repository Snapshot

{repo_lines}

## Shared Experimental Protocol

- Dataset anchor: {config['shared_protocol']['dataset_anchor']}
- Baseline: {config['shared_protocol']['baseline']}
- Variant policy: {config['shared_protocol']['variant_policy']}
- Output policy: {config['shared_protocol']['output_policy']}

## Recommended Writing Order

{priorities}

## Paper Readiness Table

{markdown_table(paper_rows)}
"""


def render_portfolio_overview(config: dict[str, Any], paper_rows: list[dict[str, Any]]) -> str:
    lines = []
    for row in paper_rows:
        lines.append(f"## {row['short_name']}: {row['title']}")
        lines.append("")
        lines.append(f"- Theme: {row['theme']}")
        lines.append(f"- Dataset: {row['dataset']}")
        lines.append(f"- Baseline: {row['baseline']}")
        lines.append(f"- Variants: {', '.join(row['variants'])}")
        lines.append(f"- Readiness: {row['score']}/10 ({row['level']})")
        lines.append(f"- Key sources: {', '.join(row['strongest_sources']) or 'n/a'}")
        lines.append("")
    return "# AssemPath Multi-Paper Portfolio\n\n" + "\n".join(lines)


def write_tsv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["\t".join(fieldnames)]
    for row in rows:
        values = [str(row.get(field, "")) for field in fieldnames]
        lines.append("\t".join(values))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def plot_readiness(paper_rows: list[dict[str, Any]], figure_dir: Path) -> None:
    figure_dir.mkdir(parents=True, exist_ok=True)

    names = [row["short_name"] for row in paper_rows]
    scores = [row["score"] for row in paper_rows]

    plt.figure(figsize=(10, 5))
    plt.bar(names, scores, color=["#4464ad", "#4f9d69", "#d17a22", "#a44a3f", "#6c5b7b"][: len(names)])
    plt.ylim(0, 10)
    plt.ylabel("Readiness score")
    plt.title("AssemPath paper portfolio readiness")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(figure_dir / "paper_readiness.png", dpi=300)
    plt.close()

    categories = ["code", "docs", "config", "script", "draft"]
    bottoms = [0] * len(names)
    colors = {
        "code": "#4464ad",
        "docs": "#8fb339",
        "config": "#f0a202",
        "script": "#d95d39",
        "draft": "#7b6d8d",
    }

    plt.figure(figsize=(10, 5))
    for category in categories:
        values = [row["category_counts"].get(category, 0) for row in paper_rows]
        plt.bar(names, values, bottom=bottoms, label=category, color=colors[category])
        bottoms = [bottom + value for bottom, value in zip(bottoms, values)]
    plt.ylabel("Number of linked assets")
    plt.title("Evidence breakdown by paper")
    plt.xticks(rotation=20, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(figure_dir / "evidence_breakdown.png", dpi=300)
    plt.close()


def setup_logging(log_path: Path) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_path, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )


def ensure_paper_folders(
    repo_root: Path,
    config: dict[str, Any],
    paper_rows: list[dict[str, Any]],
    paper_records: dict[str, list[SourceRecord]],
) -> None:
    papers_dir = repo_root / config["outputs"]["papers_dir"]
    papers_dir.mkdir(parents=True, exist_ok=True)

    for row in paper_rows:
        paper_dir = papers_dir / row["paper_id"]
        figures_dir = paper_dir / "figures"
        tables_dir = paper_dir / "tables"
        figures_dir.mkdir(parents=True, exist_ok=True)
        tables_dir.mkdir(parents=True, exist_ok=True)

        paper_dir.joinpath("methods.md").write_text(
            render_methods_markdown(row, paper_dir, row["readiness"], paper_records[row["paper_id"]]),
            encoding="utf-8",
        )
        paper_dir.joinpath("results.md").write_text(
            render_results_markdown(row, row["readiness"], paper_records[row["paper_id"]]),
            encoding="utf-8",
        )
        figures_dir.joinpath("README.md").write_text(
            render_folder_index("Planned Figures", row["figures"]),
            encoding="utf-8",
        )
        tables_dir.joinpath("README.md").write_text(
            render_folder_index("Planned Tables", row["tables"]),
            encoding="utf-8",
        )

    overview_path = papers_dir / "portfolio_overview.md"
    overview_path.write_text(render_portfolio_overview(config, paper_rows), encoding="utf-8")


def build_rows(config: dict[str, Any], repo_root: Path) -> tuple[list[dict[str, Any]], dict[str, list[SourceRecord]]]:
    paper_rows: list[dict[str, Any]] = []
    paper_records: dict[str, list[SourceRecord]] = {}

    for paper in config["papers"]:
        records = scan_sources(repo_root, paper["source_files"], paper.get("keywords", []))
        readiness = compute_readiness(paper, records)
        row = dict(paper)
        row["readiness"] = readiness
        row["score"] = readiness["score"]
        row["level"] = readiness["level"]
        row["category_counts"] = readiness["category_counts"]
        row["strongest_sources"] = readiness["strongest_sources"]
        paper_rows.append(row)
        paper_records[paper["paper_id"]] = records

    return paper_rows, paper_records


def write_results(
    repo_root: Path,
    config: dict[str, Any],
    paper_rows: list[dict[str, Any]],
    paper_records: dict[str, list[SourceRecord]],
    skip_plots: bool,
) -> None:
    results_dir = repo_root / config["outputs"]["results_dir"]
    results_dir.mkdir(parents=True, exist_ok=True)

    repo_counts = repo_snapshot(repo_root)

    summary_path = results_dir / "summary.md"
    summary_path.write_text(
        render_portfolio_summary(config, repo_counts, paper_rows),
        encoding="utf-8",
    )

    readiness_rows = []
    inventory_rows = []
    for row in paper_rows:
        readiness_rows.append(
            {
                "paper_id": row["paper_id"],
                "short_name": row["short_name"],
                "title": row["title"],
                "score": row["score"],
                "level": row["level"],
                "dataset": row["dataset"],
                "baseline": row["baseline"],
                "config_anchor": row["config_anchor"],
                "key_sources": ",".join(row["strongest_sources"]),
            }
        )
        for record in paper_records[row["paper_id"]]:
            inventory_rows.append(
                {
                    "paper_id": row["paper_id"],
                    "path": record.path,
                    "category": record.category,
                    "exists": str(record.exists),
                    "keyword_hits": record.total_keyword_hits,
                }
            )

    write_tsv(
        results_dir / "paper_readiness.tsv",
        readiness_rows,
        [
            "paper_id",
            "short_name",
            "title",
            "score",
            "level",
            "dataset",
            "baseline",
            "config_anchor",
            "key_sources",
        ],
    )
    write_tsv(
        results_dir / "source_inventory.tsv",
        inventory_rows,
        ["paper_id", "path", "category", "exists", "keyword_hits"],
    )
    write_json(results_dir / "paper_summary.json", paper_rows)

    if not skip_plots:
        plot_readiness(paper_rows, results_dir / "figures")


def run(config_path: Path, skip_plots: bool = False) -> None:
    config = load_config(config_path)
    repo_root = (config_path.parent.parent / config["project"].get("root", ".")).resolve()
    results_dir = repo_root / config["outputs"]["results_dir"]
    setup_logging(results_dir / "logs" / "paper_portfolio.log")

    logging.info("Starting paper portfolio generation from %s", config_path)
    paper_rows, paper_records = build_rows(config, repo_root)
    ensure_paper_folders(repo_root, config, paper_rows, paper_records)
    write_results(repo_root, config, paper_rows, paper_records, skip_plots)
    logging.info("Paper portfolio generation complete.")


def main() -> None:
    args = parse_args()
    run(Path(args.config).resolve(), skip_plots=args.skip_plots)


if __name__ == "__main__":
    main()
