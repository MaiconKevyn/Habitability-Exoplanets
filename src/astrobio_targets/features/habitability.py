from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from astrobio_targets.constants import CONFIG_DIR
from astrobio_targets.features.stellar import add_stellar_flags
from astrobio_targets.io import load_yaml


@dataclass(frozen=True)
class CandidateFunnelResult:
    all_candidates: pd.DataFrame
    conservative: pd.DataFrame
    broad: pd.DataFrame
    exploratory: pd.DataFrame
    counts: dict[str, int]


def load_filter_config() -> dict:
    payload = load_yaml(CONFIG_DIR / "filters.yaml")
    return payload.get("candidate_filters", {})


def add_habitable_zone_flags(frame: pd.DataFrame, config: dict | None = None) -> pd.DataFrame:
    filters = load_filter_config() if config is None else config
    temperate = filters.get("temperate_screen", {})
    conservative_min = float(temperate.get("conservative_flux_min", 0.35))
    conservative_max = float(temperate.get("conservative_flux_max", 1.8))
    optimistic_min = float(temperate.get("optimistic_flux_min", 0.25))
    optimistic_max = float(temperate.get("optimistic_flux_max", 2.2))

    output = frame.copy()
    flux_column = "incident_flux_derived"
    if flux_column not in output.columns and "incident_flux_searth" in output.columns:
        flux_column = "incident_flux_searth"
    flux = pd.to_numeric(output[flux_column], errors="coerce")
    teq = pd.to_numeric(output["equilibrium_temperature_derived_k"], errors="coerce")
    output["hz_conservative_flag"] = flux.between(
        conservative_min, conservative_max, inclusive="both"
    )
    output["hz_optimistic_flag"] = flux.between(optimistic_min, optimistic_max, inclusive="both")
    output["temperate_screen_flag"] = output["hz_optimistic_flag"] | teq.between(
        180, 320, inclusive="both"
    )
    return output


def build_candidate_funnel(
    frame: pd.DataFrame, config: dict | None = None
) -> CandidateFunnelResult:
    with_stars = add_stellar_flags(frame)
    with_hz = add_habitable_zone_flags(with_stars, config)
    mk = with_hz[with_hz["stellar_class_mk_flag"]].copy()
    conservative = mk[mk["hz_conservative_flag"]].copy()
    broad = mk[mk["temperate_screen_flag"]].copy()
    exploratory = mk[
        mk["temperate_screen_flag"]
        | pd.to_numeric(mk["equilibrium_temperature_derived_k"], errors="coerce").between(160, 350)
    ].copy()
    counts = {
        "input": int(len(frame)),
        "mk_stars": int(len(mk)),
        "conservative": int(len(conservative)),
        "broad": int(len(broad)),
        "exploratory": int(len(exploratory)),
    }
    return CandidateFunnelResult(
        all_candidates=mk,
        conservative=conservative,
        broad=broad,
        exploratory=exploratory,
        counts=counts,
    )
