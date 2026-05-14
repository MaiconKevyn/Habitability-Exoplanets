import type { ScoreInfo } from "@/lib/types";
import { formatScore } from "@/lib/target-utils";

const SCORE_PARTS: Array<{
  key: keyof ScoreInfo;
  label: string;
  tone: string;
}> = [
  { key: "physicalInterest", label: "Physical interest", tone: "cyan" },
  { key: "observability", label: "Observability", tone: "amber" },
  { key: "dataQuality", label: "Data quality", tone: "violet" },
  { key: "uncertaintyPenalty", label: "Uncertainty penalty", tone: "red" },
];

export function ScoreBreakdown({ scores }: { scores: ScoreInfo }) {
  return (
    <div className="score-breakdown" aria-label="Score decomposition">
      {SCORE_PARTS.map((part) => {
        const value = scores[part.key] ?? 0;
        return (
          <div className="score-row" key={part.key}>
            <div className="score-row-label">
              <span>{part.label}</span>
              <span className="mono">{formatScore(scores[part.key])}</span>
            </div>
            <div className="score-track">
              <span
                className={`score-fill score-fill-${part.tone}`}
                style={{ width: `${Math.max(0, Math.min(1, value)) * 100}%` }}
              />
            </div>
          </div>
        );
      })}
    </div>
  );
}
