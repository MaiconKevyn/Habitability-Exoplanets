import type { HistogramBin, TargetFilters, TargetRecord } from "./types";

const numberFormatter = new Intl.NumberFormat("en-US", {
  maximumFractionDigits: 2,
});

export function selectInitialTarget(targets: TargetRecord[]): TargetRecord | null {
  return targets[0] ?? null;
}

export function formatScore(value: number | null | undefined): string {
  if (value === null || value === undefined) {
    return "No data";
  }
  return value.toFixed(3);
}

export function formatMetric(value: number | null | undefined, unit = ""): string {
  if (value === null || value === undefined) {
    return "No data";
  }
  const formatted = numberFormatter.format(value);
  return unit ? `${formatted} ${unit}` : formatted;
}

export function isHighQualityTarget(target: TargetRecord): boolean {
  const completeness = target.quality.essentialCompleteness ?? 0;
  const dataQuality = target.scores.dataQuality ?? 0;
  const uncertainty = target.quality.measurementUncertainty ?? 1;
  return completeness >= 0.9 && dataQuality >= 0.75 && uncertainty <= 0.2;
}

export function filterTargets(
  targets: TargetRecord[],
  filters: TargetFilters,
): TargetRecord[] {
  const query = filters.query.trim().toLowerCase();
  return targets.filter((target) => {
    const searchable = `${target.planetName} ${target.hostName ?? ""}`.toLowerCase();
    if (query && !searchable.includes(query)) {
      return false;
    }
    if (
      filters.stellarClass !== "all" &&
      (target.star.stellarClass ?? "unknown") !== filters.stellarClass
    ) {
      return false;
    }
    if ((target.scores.final ?? 0) < filters.minScore) {
      return false;
    }
    const distance = target.observability.distancePc;
    if (distance === null || distance > filters.maxDistancePc) {
      return false;
    }
    if (filters.qualityOnly && !isHighQualityTarget(target)) {
      return false;
    }
    return true;
  });
}

export function buildScoreHistogram(targets: TargetRecord[], bins = 8): HistogramBin[] {
  return Array.from({ length: bins }, (_, index) => {
    const lower = index / bins;
    const upper = (index + 1) / bins;
    const count = targets.filter((target) => {
      const score = target.scores.final;
      if (score === null) {
        return false;
      }
      return index === bins - 1 ? score >= lower && score <= upper : score >= lower && score < upper;
    }).length;
    return {
      label: `${lower.toFixed(2)}-${upper.toFixed(2)}`,
      count,
    };
  });
}

export function getStellarClasses(targets: TargetRecord[]): string[] {
  return Array.from(
    new Set(targets.map((target) => target.star.stellarClass ?? "unknown")),
  ).sort();
}
