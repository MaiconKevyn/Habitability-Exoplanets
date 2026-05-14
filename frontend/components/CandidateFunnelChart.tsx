import type { TargetRecord } from "@/lib/types";

export function CandidateFunnelChart({ targets }: { targets: TargetRecord[] }) {
  const top50 = targets.filter((target) => (target.rank ?? 9999) <= 50).length;
  const top20 = targets.filter((target) => (target.rank ?? 9999) <= 20).length;
  const top10 = targets.filter((target) => (target.rank ?? 9999) <= 10).length;
  const highQuality = targets.filter((target) => target.quality.flags.length <= 2).length;
  const stages = [
    { label: "Ranked M/K target set", count: targets.length },
    { label: "Limited caveat profile", count: highQuality },
    { label: "Top 50 shortlist", count: top50 },
    { label: "Top 20 review set", count: top20 },
    { label: "Top 10 follow-up board", count: top10 },
  ];
  const maxCount = Math.max(...stages.map((stage) => stage.count), 1);

  return (
    <div className="funnel-chart" aria-label="Candidate funnel">
      {stages.map((stage) => (
        <div className="funnel-row" key={stage.label}>
          <div>
            <span>{stage.label}</span>
            <strong className="mono">{stage.count}</strong>
          </div>
          <div className="funnel-track">
            <span style={{ width: `${(stage.count / maxCount) * 100}%` }} />
          </div>
        </div>
      ))}
    </div>
  );
}
