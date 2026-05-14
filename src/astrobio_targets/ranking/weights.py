from __future__ import annotations

from astrobio_targets.constants import CONFIG_DIR
from astrobio_targets.io import load_yaml

DEFAULT_WEIGHTS = {"physical": 0.4, "observability": 0.3, "quality": 0.2, "uncertainty": 0.1}


def load_ranking_weights() -> dict[str, float]:
    payload = load_yaml(CONFIG_DIR / "ranking.yaml")
    weights = payload.get("ranking", {}).get("weights", DEFAULT_WEIGHTS)
    return {key: float(weights.get(key, DEFAULT_WEIGHTS[key])) for key in DEFAULT_WEIGHTS}
