import { CheckCircle2, GitCommitHorizontal, ShieldCheck } from "lucide-react";

import type { FrontendManifest, FrontendSummary } from "@/lib/types";

export function DataStatusBar({
  manifest,
  summary,
}: {
  manifest: FrontendManifest;
  summary: FrontendSummary;
}) {
  const generatedAt = new Intl.DateTimeFormat("en-US", {
    dateStyle: "medium",
    timeStyle: "short",
  }).format(new Date(manifest.generatedAt));

  return (
    <section className="status-bar" aria-label="Dataset status">
      <div className="status-item">
        <CheckCircle2 size={16} aria-hidden="true" />
        <span>{manifest.rowCount} ranked targets</span>
      </div>
      <div className="status-item">
        <GitCommitHorizontal size={16} aria-hidden="true" />
        <span>Dataset {summary.datasetVersion}</span>
        <span className="mono">{manifest.gitSha ?? "No Git SHA"}</span>
      </div>
      <div className="status-item">
        <ShieldCheck size={16} aria-hidden="true" />
        <span>{generatedAt}</span>
      </div>
    </section>
  );
}
