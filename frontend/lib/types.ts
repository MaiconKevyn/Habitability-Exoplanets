export type Nullable<T> = T | null;

export interface DiscoveryInfo {
  method: Nullable<string>;
  year: Nullable<number>;
}

export interface Coordinates {
  raDeg: Nullable<number>;
  decDeg: Nullable<number>;
}

export interface StarInfo {
  stellarClass: Nullable<string>;
  spectralType: Nullable<string>;
  temperatureK: Nullable<number>;
  radiusSun: Nullable<number>;
  massSun: Nullable<number>;
  luminositySun: Nullable<number>;
}

export interface PhysicalInfo {
  radiusEarth: Nullable<number>;
  massEarth: Nullable<number>;
  orbitalPeriodDays: Nullable<number>;
  semiMajorAxisAu: Nullable<number>;
  incidentFluxEarth: Nullable<number>;
  equilibriumTemperatureK: Nullable<number>;
  densityEarth: Nullable<number>;
  surfaceGravityEarth: Nullable<number>;
  escapeVelocityEarth: Nullable<number>;
}

export interface ObservabilityInfo {
  distancePc: Nullable<number>;
  tsm: Nullable<number>;
  esm: Nullable<number>;
  scaleHeightProxy: Nullable<number>;
  visualMagnitude: Nullable<number>;
  jMagnitude: Nullable<number>;
  kMagnitude: Nullable<number>;
}

export interface ScoreInfo {
  final: Nullable<number>;
  physicalInterest: Nullable<number>;
  observability: Nullable<number>;
  uncertaintyPenalty: Nullable<number>;
  dataQuality: Nullable<number>;
}

export interface UncertaintyInfo {
  p05: Nullable<number>;
  p16: Nullable<number>;
  p50: Nullable<number>;
  p84: Nullable<number>;
  p95: Nullable<number>;
  scoreWidth: Nullable<number>;
  rankMedian: Nullable<number>;
  rankP05: Nullable<number>;
  rankP95: Nullable<number>;
  rankStd: Nullable<number>;
  topKStability: Nullable<number>;
}

export interface QualityInfo {
  essentialCompleteness: Nullable<number>;
  uncertaintyCoverage: Nullable<number>;
  measurementUncertainty: Nullable<number>;
  flags: string[];
}

export interface NarrativeInfo {
  rankedHigh: Nullable<string>;
  rankedLowOrUncertain: Nullable<string>;
  positiveFeatures: string[];
  negativeFeatures: string[];
  caveats: string[];
}

export interface ProvenanceInfo {
  sourceCatalog: Nullable<string>;
  sourceTable: Nullable<string>;
  sourceReference: Nullable<string>;
  sourceReferenceText: Nullable<string>;
  gaiaSourceId: Nullable<string>;
  ticId: Nullable<string>;
}

export interface TargetRecord {
  id: string;
  rank: Nullable<number>;
  planetName: string;
  hostName: Nullable<string>;
  discovery: DiscoveryInfo;
  coordinates: Coordinates;
  star: StarInfo;
  physical: PhysicalInfo;
  observability: ObservabilityInfo;
  scores: ScoreInfo;
  uncertainty: UncertaintyInfo;
  quality: QualityInfo;
  narrative: NarrativeInfo;
  provenance: ProvenanceInfo;
}

export interface FrontendSummary {
  datasetVersion: string;
  generatedAt: string;
  gitSha: Nullable<string>;
  targetCount: number;
  topTarget: Nullable<string>;
  stellarClassCounts: Record<string, number>;
  scoreRange: {
    min: Nullable<number>;
    max: Nullable<number>;
  };
  topTargets: Array<{
    rank: Nullable<number>;
    planetName: string;
    score: Nullable<number>;
    stellarClass: Nullable<string>;
    distancePc: Nullable<number>;
  }>;
  scientificGuardrail: string;
}

export interface FrontendTargetsPayload {
  schemaVersion: string;
  summary: FrontendSummary;
  source: {
    rankingCsvPath: string;
    sourceManifestPath: Nullable<string>;
    sourceManifest: unknown;
  };
  targets: TargetRecord[];
}

export interface FrontendManifest {
  schemaVersion: string;
  datasetVersion: string;
  generatedAt: string;
  gitSha: Nullable<string>;
  rowCount: number;
  topTarget: Nullable<string>;
  source: {
    rankingCsvPath: string;
    sourceManifestPath: Nullable<string>;
    rankingCsvChecksumSha256: string;
  };
  artifacts: {
    targets: {
      path: string;
      checksumSha256: string;
    };
  };
  scientificGuardrail: string;
  columns: string[];
}

export interface TargetFilters {
  query: string;
  stellarClass: string;
  minScore: number;
  maxDistancePc: number;
  qualityOnly: boolean;
}

export interface HistogramBin {
  label: string;
  count: number;
}
