from __future__ import annotations

import json

import pandas as pd

from scripts.export_frontend_data import build_payload, export_frontend_data


def test_build_payload_creates_json_safe_targets_and_summary(tmp_path):
    csv_path = tmp_path / "ranked_targets.csv"
    source_manifest_path = tmp_path / "final_manifest.json"
    source_manifest_path.write_text(
        json.dumps({"schema_version": "0.1", "outputs": [{"path": "reports/ranked_targets.csv"}]}),
        encoding="utf-8",
    )
    pd.DataFrame(
        [
            {
                "rank": 1,
                "pl_name": "Kepler-442 b",
                "hostname": "Kepler-442",
                "source_catalog": "NASA Exoplanet Archive",
                "source_table": "pscomppars",
                "source_reference": (
                    "<a href=https://example.test target=ref>Torres et al. 2015</a>"
                ),
                "ra": 285.367,
                "dec": 39.28,
                "sy_dist_pc": 370.0,
                "pl_orbper_day": 112.3,
                "pl_orbsmax_au": 0.409,
                "pl_rade_rearth": 1.34,
                "pl_bmasse_mearth": float("nan"),
                "pl_insol_searth": 0.7,
                "equilibrium_temperature_derived_k": 233.0,
                "st_spectype": "K5V",
                "stellar_class": "K",
                "st_teff_k": 4402.0,
                "discoverymethod": "Transit",
                "disc_year": 2015,
                "physical_interest_score": 0.91,
                "observability_score": 0.64,
                "uncertainty_penalty": 0.21,
                "final_priority_score": 0.74,
                "final_priority_score_p05": 0.62,
                "final_priority_score_p50": 0.74,
                "final_priority_score_p95": 0.82,
                "uncertainty_score_width": 0.2,
                "data_quality_score": 0.8,
                "essential_completeness_fraction": 0.9,
                "uncertainty_coverage_fraction": 0.7,
                "measurement_uncertainty_fraction": 0.12,
                "top_k_stability": 0.95,
                "why_ranked_high": "temperate-size/flux physical profile",
                "why_ranked_low_or_uncertain": "missing mass uncertainty",
                "dominant_positive_features": "physical_interest_score, data_quality_score",
                "dominant_negative_features": "",
                "data_caveats": "mass estimated from proxy; low provenance confidence",
                "missing_mass_flag": True,
                "missing_radius_flag": False,
                "calculated_mass_flag": True,
                "low_provenance_confidence_flag": True,
            },
            {
                "rank": 2,
                "pl_name": "Ross 128 b",
                "hostname": "Ross 128",
                "source_catalog": "NASA Exoplanet Archive",
                "source_table": "pscomppars",
                "source_reference": "Bonfils et al. 2018",
                "ra": 176.93,
                "dec": 0.79,
                "sy_dist_pc": 3.37,
                "pl_orbper_day": 9.86,
                "pl_orbsmax_au": 0.049,
                "pl_rade_rearth": 1.11,
                "pl_bmasse_mearth": 1.4,
                "pl_insol_searth": 1.38,
                "equilibrium_temperature_derived_k": 301.0,
                "st_spectype": "M4",
                "stellar_class": "M",
                "st_teff_k": 3192.0,
                "discoverymethod": "Radial Velocity",
                "disc_year": 2017,
                "physical_interest_score": 0.86,
                "observability_score": 1.0,
                "uncertainty_penalty": 0.07,
                "final_priority_score": 0.82,
                "final_priority_score_p05": 0.75,
                "final_priority_score_p50": 0.82,
                "final_priority_score_p95": 0.9,
                "uncertainty_score_width": 0.15,
                "data_quality_score": 0.93,
                "essential_completeness_fraction": 1.0,
                "uncertainty_coverage_fraction": 0.72,
                "measurement_uncertainty_fraction": 0.06,
                "top_k_stability": 1.0,
                "why_ranked_high": "strong relative observability",
                "why_ranked_low_or_uncertain": "no major low-rank caveat",
                "dominant_positive_features": "observability_score",
                "dominant_negative_features": "",
                "data_caveats": "",
                "missing_mass_flag": False,
                "missing_radius_flag": False,
                "calculated_mass_flag": False,
                "low_provenance_confidence_flag": False,
            },
        ]
    ).to_csv(csv_path, index=False)

    payload = build_payload(
        csv_path,
        source_manifest_path=source_manifest_path,
        dataset_version="test-v0",
        generated_at="2026-05-13T00:00:00+00:00",
        git_sha="abc123",
    )

    assert payload["summary"]["targetCount"] == 2
    assert payload["summary"]["topTarget"] == "Kepler-442 b"
    assert payload["summary"]["stellarClassCounts"] == {"K": 1, "M": 1}
    assert payload["summary"]["scoreRange"] == {"min": 0.74, "max": 0.82}
    assert payload["targets"][0]["planetName"] == "Kepler-442 b"
    assert payload["targets"][0]["scores"]["final"] == 0.74
    assert payload["targets"][0]["physical"]["massEarth"] is None
    assert payload["targets"][0]["quality"]["flags"] == [
        "missing mass",
        "calculated mass",
        "low provenance confidence",
    ]
    assert payload["targets"][0]["narrative"]["positiveFeatures"] == [
        "physical_interest_score",
        "data_quality_score",
    ]
    assert payload["targets"][0]["provenance"]["sourceReferenceText"] == "Torres et al. 2015"
    json.dumps(payload, allow_nan=False)


def test_export_frontend_data_writes_targets_and_manifest(tmp_path):
    csv_path = tmp_path / "ranked_targets.csv"
    output_dir = tmp_path / "public" / "data"
    pd.DataFrame(
        [
            {
                "rank": 1,
                "pl_name": "Proxima Cen b",
                "hostname": "Proxima Cen",
                "stellar_class": "M",
                "final_priority_score": 0.81,
            }
        ]
    ).to_csv(csv_path, index=False)

    manifest = export_frontend_data(
        csv_path=csv_path,
        output_dir=output_dir,
        source_manifest_path=None,
        dataset_version="test-v0",
        generated_at="2026-05-13T00:00:00+00:00",
        git_sha="abc123",
    )

    targets_path = output_dir / "targets_v0.1.json"
    manifest_path = output_dir / "manifest.json"
    assert targets_path.exists()
    assert manifest_path.exists()
    assert manifest["datasetVersion"] == "test-v0"
    assert manifest["rowCount"] == 1
    assert manifest["artifacts"]["targets"]["path"] == "targets_v0.1.json"
    assert len(manifest["artifacts"]["targets"]["checksumSha256"]) == 64
    json.loads(targets_path.read_text(encoding="utf-8"))
    json.loads(manifest_path.read_text(encoding="utf-8"))
