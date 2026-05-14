from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Protocol

import pandas as pd

from astrobio_targets.constants import DATA_DIR, QUERIES_DIR
from astrobio_targets.provenance import sha256_file, write_json

NEA_TAP_ENDPOINT = "https://exoplanetarchive.ipac.caltech.edu/TAP"
SCHEMA_VERSION = "0.1"
DEFAULT_PSCOMPPARS_QUERY_PATH = QUERIES_DIR / "nea_pscomppars.sql"
DEFAULT_RAW_DIR = DATA_DIR / "raw" / "nea"
DEFAULT_MANIFEST_PATH = DATA_DIR / "manifests" / "nea_pscomppars_manifest.json"

NEA_PSCOMPPARS_REQUIRED_COLUMNS = [
    "pl_name",
    "hostname",
    "sy_snum",
    "sy_pnum",
    "discoverymethod",
    "disc_year",
    "pl_orbper",
    "pl_orbsmax",
    "pl_rade",
    "pl_bmasse",
    "pl_orbeccen",
    "pl_insol",
    "pl_eqt",
    "st_spectype",
    "st_teff",
    "st_rad",
    "st_mass",
    "st_lum",
    "rastr",
    "ra",
    "decstr",
    "dec",
    "sy_dist",
    "sy_vmag",
    "sy_jmag",
    "sy_kmag",
]


class TapService(Protocol):
    def search(self, query: str) -> Any:
        """Run an ADQL query and return a TAP result."""


@dataclass(frozen=True)
class NeaIngestResult:
    frame: pd.DataFrame
    output_path: Path
    manifest_path: Path
    checksum_sha256: str
    from_cache: bool


def load_pscomppars_query(query_path: Path = DEFAULT_PSCOMPPARS_QUERY_PATH) -> str:
    return query_path.read_text(encoding="utf-8").strip()


def create_tap_service(endpoint: str = NEA_TAP_ENDPOINT) -> TapService:
    import pyvo

    return pyvo.dal.TAPService(endpoint)


def fetch_pscomppars(
    raw_dir: Path = DEFAULT_RAW_DIR,
    manifest_path: Path = DEFAULT_MANIFEST_PATH,
    query_path: Path = DEFAULT_PSCOMPPARS_QUERY_PATH,
    tap_service: TapService | None = None,
    force: bool = False,
    endpoint: str = NEA_TAP_ENDPOINT,
) -> NeaIngestResult:
    raw_dir.mkdir(parents=True, exist_ok=True)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)

    cached_path = _latest_cache_path(raw_dir)
    if cached_path is not None and not force:
        return _read_cached_pscomppars(cached_path, manifest_path)

    query = load_pscomppars_query(query_path)
    service = tap_service if tap_service is not None else create_tap_service(endpoint)
    frame = _tap_result_to_frame(service.search(query))
    _require_columns(frame, NEA_PSCOMPPARS_REQUIRED_COLUMNS)

    downloaded_at = datetime.now(UTC)
    output_path = raw_dir / f"pscomppars_{downloaded_at:%Y%m%dT%H%M%SZ}.parquet"
    frame.to_parquet(output_path, index=False)
    checksum = sha256_file(output_path)

    manifest = {
        "source": "NASA Exoplanet Archive",
        "table": "pscomppars",
        "endpoint": endpoint,
        "query_path": str(query_path),
        "query": query,
        "downloaded_at_utc": downloaded_at.isoformat(),
        "output_path": str(output_path),
        "checksum_sha256": checksum,
        "schema_version": SCHEMA_VERSION,
        "row_count": int(len(frame)),
        "column_count": int(len(frame.columns)),
        "required_columns": NEA_PSCOMPPARS_REQUIRED_COLUMNS,
        "license_or_citation": (
            "NASA Exoplanet Archive; cite archive and upstream literature for scientific use."
        ),
    }
    write_json(manifest_path, manifest)

    return NeaIngestResult(
        frame=frame,
        output_path=output_path,
        manifest_path=manifest_path,
        checksum_sha256=checksum,
        from_cache=False,
    )


def _latest_cache_path(raw_dir: Path) -> Path | None:
    candidates = sorted(raw_dir.glob("pscomppars_*.parquet"))
    if not candidates:
        return None
    return candidates[-1]


def _read_cached_pscomppars(cache_path: Path, manifest_path: Path) -> NeaIngestResult:
    frame = pd.read_parquet(cache_path)
    checksum = sha256_file(cache_path)
    return NeaIngestResult(
        frame=frame,
        output_path=cache_path,
        manifest_path=manifest_path,
        checksum_sha256=checksum,
        from_cache=True,
    )


def _tap_result_to_frame(result: Any) -> pd.DataFrame:
    table_like = result.to_table() if hasattr(result, "to_table") else result
    if hasattr(table_like, "to_pandas"):
        frame = table_like.to_pandas()
    else:
        frame = pd.DataFrame(table_like)
    return frame.copy()


def _require_columns(frame: pd.DataFrame, columns: list[str]) -> None:
    missing = [column for column in columns if column not in frame.columns]
    if missing:
        missing_list = ", ".join(missing)
        raise ValueError(f"NEA pscomppars response is missing required column(s): {missing_list}")
