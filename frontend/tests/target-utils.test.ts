import { describe, expect, it } from "vitest";

import {
  buildScoreHistogram,
  filterTargets,
  formatMetric,
  formatScore,
  selectInitialTarget,
} from "../lib/target-utils";
import type { TargetRecord } from "../lib/types";

const targets: TargetRecord[] = [
  {
    id: "1-teegarden",
    rank: 1,
    planetName: "Teegarden's Star b",
    hostName: "Teegarden's Star",
    discovery: { method: "Radial Velocity", year: 2019 },
    coordinates: { raDeg: 43.26, decDeg: 16.86 },
    star: { stellarClass: "M", spectralType: "M7.0 V", temperatureK: 3034, radiusSun: 0.12, massSun: 0.097, luminositySun: 0.000722 },
    physical: { radiusEarth: 1.05, massEarth: 1.16, orbitalPeriodDays: 4.906, semiMajorAxisAu: 0.0259, incidentFluxEarth: 1.08, equilibriumTemperatureK: 277, densityEarth: 1, surfaceGravityEarth: 1.05, escapeVelocityEarth: 1.05 },
    observability: { distancePc: 3.83, tsm: 402, esm: 0.013, scaleHeightProxy: 263, visualMagnitude: 15.13, jMagnitude: 8.394, kMagnitude: 7.585 },
    scores: { final: 0.842173, physicalInterest: 0.882, observability: 1, uncertaintyPenalty: 0.063, dataQuality: 0.977 },
    uncertainty: { p05: 0.77, p16: 0.79, p50: 0.84, p84: 0.88, p95: 0.91, scoreWidth: 0.14, rankMedian: 1, rankP05: 1, rankP95: 1, rankStd: 0, topKStability: 1 },
    quality: { essentialCompleteness: 1, uncertaintyCoverage: 0.91, measurementUncertainty: 0.06, flags: ["low provenance confidence"] },
    narrative: { rankedHigh: "temperate-size/flux physical profile", rankedLowOrUncertain: "no major low-rank caveat", positiveFeatures: ["observability_score"], negativeFeatures: [], caveats: ["low provenance confidence"] },
    provenance: { sourceCatalog: "NASA Exoplanet Archive", sourceTable: "pscomppars", sourceReference: "Zechmeister et al. 2019", sourceReferenceText: "Zechmeister et al. 2019", gaiaSourceId: "Gaia DR3 1", ticId: "TIC 1" },
  },
  {
    id: "2-k-target",
    rank: 2,
    planetName: "K Target c",
    hostName: "K Target",
    discovery: { method: "Transit", year: 2020 },
    coordinates: { raDeg: 10, decDeg: -5 },
    star: { stellarClass: "K", spectralType: "K5V", temperatureK: 4400, radiusSun: 0.7, massSun: 0.72, luminositySun: 0.2 },
    physical: { radiusEarth: 1.4, massEarth: null, orbitalPeriodDays: 120, semiMajorAxisAu: 0.4, incidentFluxEarth: 0.7, equilibriumTemperatureK: 233, densityEarth: null, surfaceGravityEarth: null, escapeVelocityEarth: null },
    observability: { distancePc: 370, tsm: 22, esm: null, scaleHeightProxy: 40, visualMagnitude: null, jMagnitude: null, kMagnitude: null },
    scores: { final: 0.61, physicalInterest: 0.9, observability: 0.34, uncertaintyPenalty: 0.2, dataQuality: 0.8 },
    uncertainty: { p05: 0.5, p16: 0.55, p50: 0.61, p84: 0.68, p95: 0.72, scoreWidth: 0.22, rankMedian: 2, rankP05: 2, rankP95: 4, rankStd: 0.8, topKStability: 0.7 },
    quality: { essentialCompleteness: 0.9, uncertaintyCoverage: 0.7, measurementUncertainty: 0.12, flags: ["missing mass"] },
    narrative: { rankedHigh: "temperate-size profile", rankedLowOrUncertain: "distant target", positiveFeatures: ["physical_interest_score"], negativeFeatures: ["observability_score"], caveats: ["missing mass"] },
    provenance: { sourceCatalog: "NASA Exoplanet Archive", sourceTable: "pscomppars", sourceReference: "Catalog", sourceReferenceText: "Catalog", gaiaSourceId: null, ticId: null },
  },
];

describe("target utilities", () => {
  it("filters targets by text, stellar class, score, and distance", () => {
    expect(
      filterTargets(targets, {
        query: "teegarden",
        stellarClass: "all",
        minScore: 0,
        maxDistancePc: 500,
        qualityOnly: false,
      }),
    ).toHaveLength(1);

    expect(
      filterTargets(targets, {
        query: "",
        stellarClass: "M",
        minScore: 0.8,
        maxDistancePc: 10,
        qualityOnly: true,
      }).map((target) => target.id),
    ).toEqual(["1-teegarden"]);
  });

  it("selects the first visible target and formats scientific metrics", () => {
    expect(selectInitialTarget(targets)?.planetName).toBe("Teegarden's Star b");
    expect(selectInitialTarget([])).toBeNull();
    expect(formatScore(0.842173)).toBe("0.842");
    expect(formatMetric(3.83078, "pc")).toBe("3.83 pc");
    expect(formatMetric(null, "K")).toBe("No data");
  });

  it("builds stable score histogram bins", () => {
    expect(buildScoreHistogram(targets, 4)).toEqual([
      { label: "0.00-0.25", count: 0 },
      { label: "0.25-0.50", count: 0 },
      { label: "0.50-0.75", count: 1 },
      { label: "0.75-1.00", count: 1 },
    ]);
  });
});
