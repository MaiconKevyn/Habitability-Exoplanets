from __future__ import annotations

from pydantic import BaseModel, Field


class TargetRecord(BaseModel):
    pl_name: str
    hostname: str
    source_catalog: str = "NASA Exoplanet Archive"
    source_table: str = "pscomppars"
    pl_rade_rearth: float | None = None
    pl_bmasse_mearth: float | None = None
    pl_insol_searth: float | None = None
    st_spectype: str | None = None
    st_teff_k: float | None = Field(default=None, ge=0)
    final_priority_score: float | None = Field(default=None, ge=0, le=1)
