import { Crosshair, FileText, Gauge, Satellite, Sparkles } from "lucide-react";

import type { TargetRecord } from "@/lib/types";
import { formatMetric, formatScore } from "@/lib/target-utils";

import { OrbitMiniMap } from "./OrbitMiniMap";
import { QualityFlagList } from "./QualityFlagList";
import { ScoreBreakdown } from "./ScoreBreakdown";

function MetricTile({
  label,
  value,
  tone = "neutral",
}: {
  label: string;
  value: string;
  tone?: "neutral" | "cyan" | "amber";
}) {
  return (
    <div className={`metric-tile metric-tile-${tone}`}>
      <span>{label}</span>
      <strong className="mono">{value}</strong>
    </div>
  );
}

export function TargetDetail({ target }: { target: TargetRecord | null }) {
  if (!target) {
    return (
      <aside className="target-detail empty-detail">
        <Crosshair size={24} aria-hidden="true" />
        <p>No target matches the active filter set.</p>
      </aside>
    );
  }

  return (
    <aside className="target-detail" aria-label={`Target detail for ${target.planetName}`}>
      <div className="detail-heading">
        <div>
          <span className="section-kicker">Selected target</span>
          <h2>{target.planetName}</h2>
          <p>{target.hostName ?? "Host star unavailable"}</p>
        </div>
        <div className="rank-chip">
          <span>Rank</span>
          <strong className="mono">{target.rank ?? "No data"}</strong>
        </div>
      </div>

      <div className="score-hero">
        <span>Final priority score</span>
        <strong className="mono">{formatScore(target.scores.final)}</strong>
      </div>

      <ScoreBreakdown scores={target.scores} />

      <div className="metric-grid">
        <MetricTile
          label="Distance"
          tone="cyan"
          value={formatMetric(target.observability.distancePc, "pc")}
        />
        <MetricTile
          label="Radius"
          value={formatMetric(target.physical.radiusEarth, "Earth radii")}
        />
        <MetricTile
          label="Flux"
          tone="amber"
          value={formatMetric(target.physical.incidentFluxEarth, "Earth flux")}
        />
        <MetricTile
          label="Temperature"
          value={formatMetric(target.physical.equilibriumTemperatureK, "K")}
        />
      </div>

      <div className="detail-section">
        <h3>
          <Sparkles size={16} aria-hidden="true" />
          Ranking rationale
        </h3>
        <p>{target.narrative.rankedHigh ?? "No ranking rationale was exported."}</p>
        <p className="muted-copy">
          {target.narrative.rankedLowOrUncertain ?? "No uncertainty note was exported."}
        </p>
      </div>

      <div className="detail-section split-detail">
        <div>
          <h3>
            <Gauge size={16} aria-hidden="true" />
            Quality
          </h3>
          <QualityFlagList flags={target.quality.flags} />
        </div>
        <OrbitMiniMap target={target} />
      </div>

      <div className="detail-section">
        <h3>
          <Satellite size={16} aria-hidden="true" />
          Observability
        </h3>
        <div className="inline-metrics">
          <span>TSM {formatMetric(target.observability.tsm)}</span>
          <span>ESM {formatMetric(target.observability.esm)}</span>
          <span>J {formatMetric(target.observability.jMagnitude)}</span>
        </div>
      </div>

      <div className="detail-section">
        <h3>
          <FileText size={16} aria-hidden="true" />
          Provenance
        </h3>
        <p>{target.provenance.sourceReferenceText ?? target.provenance.sourceCatalog}</p>
      </div>
    </aside>
  );
}
