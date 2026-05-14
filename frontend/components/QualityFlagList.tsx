import { AlertTriangle, CheckCircle2 } from "lucide-react";

export function QualityFlagList({ flags }: { flags: string[] }) {
  if (flags.length === 0) {
    return (
      <div className="quality-flags quality-flags-clean">
        <CheckCircle2 size={15} aria-hidden="true" />
        No quality flags
      </div>
    );
  }

  return (
    <ul className="quality-flags" aria-label="Quality flags">
      {flags.map((flag) => (
        <li key={flag}>
          <AlertTriangle size={14} aria-hidden="true" />
          {flag}
        </li>
      ))}
    </ul>
  );
}
