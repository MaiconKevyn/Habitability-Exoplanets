import { BarChart3, FlaskConical, Route, ShieldAlert } from "lucide-react";

import type { FrontendManifest, FrontendSummary } from "@/lib/types";

export function MethodologyPanel({
  manifest,
  summary,
}: {
  manifest: FrontendManifest;
  summary: FrontendSummary;
}) {
  return (
    <section className="method-panel" id="methodology" aria-labelledby="methodology-title">
      <div className="section-heading">
        <span className="section-kicker">Methodology</span>
        <h2 id="methodology-title">Reproducible prioritization pipeline</h2>
      </div>
      <div className="method-grid">
        <article>
          <FlaskConical size={18} aria-hidden="true" />
          <h3>Source of truth</h3>
          <p>
            Scores are exported from the Python pipeline and loaded as static artifacts. The
            browser does not recompute scientific ranking.
          </p>
        </article>
        <article>
          <Route size={18} aria-hidden="true" />
          <h3>Traceability</h3>
          <p>
            Dataset {summary.datasetVersion} uses {manifest.source.rankingCsvPath} with checksum{" "}
            <span className="mono">{manifest.source.rankingCsvChecksumSha256.slice(0, 12)}</span>.
          </p>
        </article>
        <article>
          <ShieldAlert size={18} aria-hidden="true" />
          <h3>Scientific guardrail</h3>
          <p>{summary.scientificGuardrail}</p>
        </article>
        <article>
          <BarChart3 size={18} aria-hidden="true" />
          <h3>Benchmark context</h3>
          <p>
            ML baselines and weak benchmark matching remain documented outputs. The UI presents
            ranking evidence and does not promote baseline predictions to scientific truth.
          </p>
        </article>
      </div>
    </section>
  );
}
