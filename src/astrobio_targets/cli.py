from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from astrobio_targets.data.nea import fetch_pscomppars
from astrobio_targets.pipeline import (
    run_explain,
    run_features,
    run_rank,
    run_report,
    run_reproduce,
    run_train,
    run_validate,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="astrobio-targets",
        description=(
            "Reproducible tooling for prioritizing potentially temperate M/K-star "
            "exoplanet targets without making habitability or life-detection claims."
        ),
    )
    subparsers = parser.add_subparsers(dest="command")

    ingest = subparsers.add_parser("ingest", help="Download or load cached source data.")
    ingest.add_argument(
        "--sources",
        default="nea",
        help="Comma-separated sources to ingest. Checkpoint 1 supports: nea.",
    )
    ingest.add_argument(
        "--force",
        action="store_true",
        help="Refresh source data even if cache exists.",
    )

    subparsers.add_parser(
        "validate", help="Normalize source data and generate data-quality reports."
    )
    subparsers.add_parser(
        "features", help="Generate candidate features and candidate-funnel report."
    )
    subparsers.add_parser("rank", help="Generate explainable target ranking.")
    subparsers.add_parser("train", help="Train weak-label ML baselines.")
    subparsers.add_parser("explain", help="Generate explainability and audit reports.")
    subparsers.add_parser("report", help="Generate figures, documentation, and paper draft.")
    subparsers.add_parser("reproduce", help="Run the full reproducible pipeline.")

    return parser


def _run_ingest(sources: str, force: bool) -> int:
    selected = {source.strip().lower() for source in sources.split(",") if source.strip()}
    unsupported = selected - {"nea"}
    if unsupported:
        unsupported_sources = ", ".join(sorted(unsupported))
        raise SystemExit(f"Unsupported source(s) for Checkpoint 1: {unsupported_sources}")

    if "nea" in selected:
        result = fetch_pscomppars(force=force)
        cache_state = "cache" if result.from_cache else "download"
        print(f"NEA pscomppars {cache_state}: {result.output_path}")
        print(f"Manifest: {result.manifest_path}")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    if args.command == "ingest":
        return _run_ingest(args.sources, args.force)

    commands = {
        "validate": run_validate,
        "features": run_features,
        "rank": run_rank,
        "train": run_train,
        "explain": run_explain,
        "report": run_report,
        "reproduce": run_reproduce,
    }
    if args.command in commands:
        output_path = commands[args.command]()
        print(f"{args.command} complete: {output_path}")
        return 0

    parser.error(f"Unknown command: {args.command}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
