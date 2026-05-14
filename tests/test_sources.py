import json
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from astrobio_targets.data.nea import (
    NEA_PSCOMPPARS_REQUIRED_COLUMNS,
    fetch_pscomppars,
    load_pscomppars_query,
)


def _sample_pscomppars_frame():
    string_columns = {
        "pl_name",
        "hostname",
        "discoverymethod",
        "st_spectype",
        "rastr",
        "decstr",
    }
    data = {
        column: [1.0] for column in NEA_PSCOMPPARS_REQUIRED_COLUMNS if column not in string_columns
    }
    data.update(
        {
            "pl_name": ["TRAPPIST-1 e"],
            "hostname": ["TRAPPIST-1"],
            "discoverymethod": ["Transit"],
            "st_spectype": ["M8 V"],
            "rastr": ["23h06m29.28s"],
            "decstr": ["-05d02m28.6s"],
        }
    )
    return pd.DataFrame(data)


class FakeTapResult:
    def __init__(self, frame):
        self._frame = frame

    def to_table(self):
        return self

    def to_pandas(self):
        return self._frame.copy()


class FakeTapService:
    def __init__(self, frame):
        self.frame = frame
        self.queries = []

    def search(self, query):
        self.queries.append(query)
        return FakeTapResult(self.frame)


class FailingTapService:
    def search(self, query):
        raise RuntimeError("network unavailable")


class NeaSourceTests(unittest.TestCase):
    def test_load_pscomppars_query_reads_saved_adql(self):
        query = load_pscomppars_query()

        self.assertIn("FROM pscomppars", query)
        self.assertGreaterEqual(query.count(","), 20)

    def test_fetch_pscomppars_writes_parquet_cache_and_manifest(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_path = Path(tmp_dir)
            service = FakeTapService(_sample_pscomppars_frame())

            result = fetch_pscomppars(
                raw_dir=tmp_path / "raw",
                manifest_path=tmp_path / "manifests" / "nea_pscomppars_manifest.json",
                tap_service=service,
                force=True,
            )

            self.assertEqual(["TRAPPIST-1 e"], result.frame["pl_name"].tolist())
            self.assertTrue(result.output_path.exists())
            self.assertTrue(result.manifest_path.exists())
            self.assertIn("FROM pscomppars", service.queries[0])

            manifest = json.loads(result.manifest_path.read_text(encoding="utf-8"))
            self.assertEqual("NASA Exoplanet Archive", manifest["source"])
            self.assertEqual("pscomppars", manifest["table"])
            self.assertEqual(str(result.output_path), manifest["output_path"])
            self.assertEqual(result.checksum_sha256, manifest["checksum_sha256"])
            self.assertGreaterEqual(manifest["column_count"], 20)
            self.assertIn("query", manifest)
            self.assertIn("downloaded_at_utc", manifest)

    def test_fetch_pscomppars_uses_existing_cache_when_tap_fails(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_path = Path(tmp_dir)
            raw_dir = tmp_path / "raw"
            manifest_path = tmp_path / "manifests" / "nea_pscomppars_manifest.json"

            first = fetch_pscomppars(
                raw_dir=raw_dir,
                manifest_path=manifest_path,
                tap_service=FakeTapService(_sample_pscomppars_frame()),
                force=True,
            )
            cached = fetch_pscomppars(
                raw_dir=raw_dir,
                manifest_path=manifest_path,
                tap_service=FailingTapService(),
                force=False,
            )

            self.assertEqual(first.output_path, cached.output_path)
            self.assertEqual(["TRAPPIST-1 e"], cached.frame["pl_name"].tolist())


if __name__ == "__main__":
    unittest.main()
