from __future__ import annotations

import argparse
import hashlib
import html
import json
import math
import re
import subprocess
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pandas as pd

DEFAULT_CSV_PATH = Path("reports/ranked_targets_v0.1.csv")
DEFAULT_OUTPUT_DIR = Path("frontend/public/data")
DEFAULT_SOURCE_MANIFEST_PATH = Path("data/manifests/final_manifest_v0.1.json")
DEFAULT_DATASET_VERSION = "v0.1"
TARGETS_FILENAME = "targets_v0.1.json"
MANIFEST_FILENAME = "manifest.json"

HTML_TAG_RE = re.compile(r"<[^>]+>")
SLUG_RE = re.compile(r"[^a-z0-9]+")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def current_git_sha() -> str | None:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip() or None


def utc_now_iso() -> str:
    return datetime.now(UTC).isoformat()


def is_missing(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, float) and math.isnan(value):
        return True
    try:
        return bool(pd.isna(value))
    except (TypeError, ValueError):
        return False


def as_text(row: pd.Series, column: str) -> str | None:
    value = row.get(column)
    if is_missing(value):
        return None
    text = str(value).strip()
    return text or None


def as_float(row: pd.Series, column: str) -> float | None:
    value = row.get(column)
    if is_missing(value):
        return None
    try:
        converted = float(value)
    except (TypeError, ValueError):
        return None
    if math.isnan(converted) or math.isinf(converted):
        return None
    return round(converted, 6)


def as_int(row: pd.Series, column: str) -> int | None:
    value = row.get(column)
    if is_missing(value):
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def as_bool(row: pd.Series, column: str) -> bool:
    value = row.get(column)
    if is_missing(value):
        return False
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "y"}
    return bool(value)


def strip_html(value: str | None) -> str | None:
    if not value:
        return None
    return html.unescape(HTML_TAG_RE.sub("", value)).strip() or None


def split_feature_list(value: str | None) -> list[str]:
    if not value:
        return []
    return [part.strip() for part in value.split(",") if part.strip()]


def slugify(value: str) -> str:
    slug = SLUG_RE.sub("-", value.lower()).strip("-")
    return slug or "target"


def build_quality_flags(row: pd.Series) -> list[str]:
    flag_columns = {
        "missing_mass_flag": "missing mass",
        "missing_radius_flag": "missing radius",
        "calculated_mass_flag": "calculated mass",
        "calculated_radius_flag": "calculated radius",
        "missing_stellar_radius_flag": "missing stellar radius",
        "missing_jmag_flag": "missing J magnitude",
        "high_eccentricity_flag": "high eccentricity",
        "multi_reference_composite_flag": "multi-reference composite",
        "low_provenance_confidence_flag": "low provenance confidence",
        "pl_orbsmax_derived_flag": "derived semi-major axis",
    }
    return [label for column, label in flag_columns.items() if as_bool(row, column)]


def build_target(row: pd.Series) -> dict[str, Any]:
    planet_name = as_text(row, "pl_name") or "Unnamed target"
    rank = as_int(row, "rank")
    source_reference = as_text(row, "source_reference")
    target_id = f"{rank or 0}-{slugify(planet_name)}"
    return {
        "id": target_id,
        "rank": rank,
        "planetName": planet_name,
        "hostName": as_text(row, "hostname"),
        "discovery": {
            "method": as_text(row, "discoverymethod"),
            "year": as_int(row, "disc_year"),
        },
        "coordinates": {
            "raDeg": as_float(row, "ra"),
            "decDeg": as_float(row, "dec"),
        },
        "star": {
            "stellarClass": as_text(row, "stellar_class"),
            "spectralType": as_text(row, "st_spectype"),
            "temperatureK": as_float(row, "st_teff_k"),
            "radiusSun": as_float(row, "st_rad_rsun"),
            "massSun": as_float(row, "st_mass_msun"),
            "luminositySun": as_float(row, "st_lum_lsun"),
        },
        "physical": {
            "radiusEarth": as_float(row, "pl_rade_rearth"),
            "massEarth": as_float(row, "pl_bmasse_mearth"),
            "orbitalPeriodDays": as_float(row, "pl_orbper_day"),
            "semiMajorAxisAu": as_float(row, "pl_orbsmax_au"),
            "incidentFluxEarth": as_float(row, "pl_insol_searth")
            or as_float(row, "incident_flux_derived"),
            "equilibriumTemperatureK": as_float(row, "equilibrium_temperature_derived_k")
            or as_float(row, "pl_eqt_k"),
            "densityEarth": as_float(row, "density_earth"),
            "surfaceGravityEarth": as_float(row, "surface_gravity_earth"),
            "escapeVelocityEarth": as_float(row, "escape_velocity_earth"),
        },
        "observability": {
            "distancePc": as_float(row, "sy_dist_pc"),
            "tsm": as_float(row, "tsm"),
            "esm": as_float(row, "esm"),
            "scaleHeightProxy": as_float(row, "scale_height_proxy"),
            "visualMagnitude": as_float(row, "sy_vmag"),
            "jMagnitude": as_float(row, "sy_jmag"),
            "kMagnitude": as_float(row, "sy_kmag"),
        },
        "scores": {
            "final": as_float(row, "final_priority_score"),
            "physicalInterest": as_float(row, "physical_interest_score"),
            "observability": as_float(row, "observability_score"),
            "uncertaintyPenalty": as_float(row, "uncertainty_penalty"),
            "dataQuality": as_float(row, "data_quality_score"),
        },
        "uncertainty": {
            "p05": as_float(row, "final_priority_score_p05"),
            "p16": as_float(row, "final_priority_score_p16"),
            "p50": as_float(row, "final_priority_score_p50"),
            "p84": as_float(row, "final_priority_score_p84"),
            "p95": as_float(row, "final_priority_score_p95"),
            "scoreWidth": as_float(row, "uncertainty_score_width"),
            "rankMedian": as_float(row, "rank_median"),
            "rankP05": as_float(row, "rank_p05"),
            "rankP95": as_float(row, "rank_p95"),
            "rankStd": as_float(row, "rank_std"),
            "topKStability": as_float(row, "top_k_stability"),
        },
        "quality": {
            "essentialCompleteness": as_float(row, "essential_completeness_fraction"),
            "uncertaintyCoverage": as_float(row, "uncertainty_coverage_fraction"),
            "measurementUncertainty": as_float(row, "measurement_uncertainty_fraction"),
            "flags": build_quality_flags(row),
        },
        "narrative": {
            "rankedHigh": as_text(row, "why_ranked_high"),
            "rankedLowOrUncertain": as_text(row, "why_ranked_low_or_uncertain"),
            "positiveFeatures": split_feature_list(as_text(row, "dominant_positive_features")),
            "negativeFeatures": split_feature_list(as_text(row, "dominant_negative_features")),
            "caveats": split_feature_list(as_text(row, "data_caveats")),
        },
        "provenance": {
            "sourceCatalog": as_text(row, "source_catalog"),
            "sourceTable": as_text(row, "source_table"),
            "sourceReference": source_reference,
            "sourceReferenceText": strip_html(source_reference),
            "gaiaSourceId": as_text(row, "gaia_source_id"),
            "ticId": as_text(row, "tic_id"),
        },
    }


def build_summary(
    targets: list[dict[str, Any]],
    *,
    dataset_version: str,
    generated_at: str,
    git_sha: str | None,
) -> dict[str, Any]:
    scores = [
        target["scores"]["final"]
        for target in targets
        if target.get("scores", {}).get("final") is not None
    ]
    stellar_classes = Counter(
        target["star"]["stellarClass"] or "unknown"
        for target in targets
        if target.get("star") is not None
    )
    top_targets = [
        {
            "rank": target["rank"],
            "planetName": target["planetName"],
            "score": target["scores"]["final"],
            "stellarClass": target["star"]["stellarClass"],
            "distancePc": target["observability"]["distancePc"],
        }
        for target in targets[:10]
    ]
    return {
        "datasetVersion": dataset_version,
        "generatedAt": generated_at,
        "gitSha": git_sha,
        "targetCount": len(targets),
        "topTarget": targets[0]["planetName"] if targets else None,
        "stellarClassCounts": dict(sorted(stellar_classes.items())),
        "scoreRange": {
            "min": round(min(scores), 6) if scores else None,
            "max": round(max(scores), 6) if scores else None,
        },
        "topTargets": top_targets,
        "scientificGuardrail": (
            "Priority scores rank follow-up interest from public catalog data; "
            "they are not detections of habitability or life."
        ),
    }


def load_source_manifest(path: Path | None) -> dict[str, Any] | None:
    if path is None or not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def build_payload(
    csv_path: Path,
    *,
    source_manifest_path: Path | None = DEFAULT_SOURCE_MANIFEST_PATH,
    dataset_version: str = DEFAULT_DATASET_VERSION,
    generated_at: str | None = None,
    git_sha: str | None = None,
) -> dict[str, Any]:
    if not csv_path.exists():
        raise FileNotFoundError(f"Ranking CSV not found: {csv_path}")
    generated_at = generated_at or utc_now_iso()
    git_sha = git_sha if git_sha is not None else current_git_sha()
    frame = pd.read_csv(csv_path)
    targets = [build_target(row) for _, row in frame.sort_values("rank").iterrows()]
    return {
        "schemaVersion": "frontend-targets/v1",
        "summary": build_summary(
            targets,
            dataset_version=dataset_version,
            generated_at=generated_at,
            git_sha=git_sha,
        ),
        "source": {
            "rankingCsvPath": str(csv_path),
            "sourceManifestPath": str(source_manifest_path) if source_manifest_path else None,
            "sourceManifest": load_source_manifest(source_manifest_path),
        },
        "targets": targets,
    }


def export_frontend_data(
    *,
    csv_path: Path = DEFAULT_CSV_PATH,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
    source_manifest_path: Path | None = DEFAULT_SOURCE_MANIFEST_PATH,
    dataset_version: str = DEFAULT_DATASET_VERSION,
    generated_at: str | None = None,
    git_sha: str | None = None,
) -> dict[str, Any]:
    generated_at = generated_at or utc_now_iso()
    git_sha = git_sha if git_sha is not None else current_git_sha()
    payload = build_payload(
        csv_path,
        source_manifest_path=source_manifest_path,
        dataset_version=dataset_version,
        generated_at=generated_at,
        git_sha=git_sha,
    )
    targets_path = output_dir / TARGETS_FILENAME
    manifest_path = output_dir / MANIFEST_FILENAME
    write_json(targets_path, payload)
    manifest = {
        "schemaVersion": "frontend-manifest/v1",
        "datasetVersion": dataset_version,
        "generatedAt": generated_at,
        "gitSha": git_sha,
        "rowCount": payload["summary"]["targetCount"],
        "topTarget": payload["summary"]["topTarget"],
        "source": {
            "rankingCsvPath": str(csv_path),
            "sourceManifestPath": str(source_manifest_path) if source_manifest_path else None,
            "rankingCsvChecksumSha256": sha256_file(csv_path),
        },
        "artifacts": {
            "targets": {
                "path": TARGETS_FILENAME,
                "checksumSha256": sha256_file(targets_path),
            }
        },
        "scientificGuardrail": payload["summary"]["scientificGuardrail"],
        "columns": list(pd.read_csv(csv_path, nrows=0).columns),
    }
    write_json(manifest_path, manifest)
    return manifest


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Export ranking artifacts for the Next.js frontend."
    )
    parser.add_argument("--csv-path", type=Path, default=DEFAULT_CSV_PATH)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--source-manifest-path", type=Path, default=DEFAULT_SOURCE_MANIFEST_PATH)
    parser.add_argument("--dataset-version", default=DEFAULT_DATASET_VERSION)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    manifest = export_frontend_data(
        csv_path=args.csv_path,
        output_dir=args.output_dir,
        source_manifest_path=args.source_manifest_path,
        dataset_version=args.dataset_version,
    )
    print(
        f"Wrote {manifest['rowCount']} frontend targets to "
        f"{args.output_dir / TARGETS_FILENAME}"
    )


if __name__ == "__main__":
    main()
