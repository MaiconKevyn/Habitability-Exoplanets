import { readFile } from "node:fs/promises";
import path from "node:path";

import { z } from "zod";

import type { FrontendManifest, FrontendTargetsPayload } from "./types";

const nullableNumber = z.number().nullable();
const nullableString = z.string().nullable();

const targetSchema = z.object({
  id: z.string(),
  rank: nullableNumber,
  planetName: z.string(),
  hostName: nullableString,
  discovery: z.object({ method: nullableString, year: nullableNumber }),
  coordinates: z.object({ raDeg: nullableNumber, decDeg: nullableNumber }),
  star: z.object({
    stellarClass: nullableString,
    spectralType: nullableString,
    temperatureK: nullableNumber,
    radiusSun: nullableNumber,
    massSun: nullableNumber,
    luminositySun: nullableNumber,
  }),
  physical: z.object({
    radiusEarth: nullableNumber,
    massEarth: nullableNumber,
    orbitalPeriodDays: nullableNumber,
    semiMajorAxisAu: nullableNumber,
    incidentFluxEarth: nullableNumber,
    equilibriumTemperatureK: nullableNumber,
    densityEarth: nullableNumber,
    surfaceGravityEarth: nullableNumber,
    escapeVelocityEarth: nullableNumber,
  }),
  observability: z.object({
    distancePc: nullableNumber,
    tsm: nullableNumber,
    esm: nullableNumber,
    scaleHeightProxy: nullableNumber,
    visualMagnitude: nullableNumber,
    jMagnitude: nullableNumber,
    kMagnitude: nullableNumber,
  }),
  scores: z.object({
    final: nullableNumber,
    physicalInterest: nullableNumber,
    observability: nullableNumber,
    uncertaintyPenalty: nullableNumber,
    dataQuality: nullableNumber,
  }),
  uncertainty: z.object({
    p05: nullableNumber,
    p16: nullableNumber,
    p50: nullableNumber,
    p84: nullableNumber,
    p95: nullableNumber,
    scoreWidth: nullableNumber,
    rankMedian: nullableNumber,
    rankP05: nullableNumber,
    rankP95: nullableNumber,
    rankStd: nullableNumber,
    topKStability: nullableNumber,
  }),
  quality: z.object({
    essentialCompleteness: nullableNumber,
    uncertaintyCoverage: nullableNumber,
    measurementUncertainty: nullableNumber,
    flags: z.array(z.string()),
  }),
  narrative: z.object({
    rankedHigh: nullableString,
    rankedLowOrUncertain: nullableString,
    positiveFeatures: z.array(z.string()),
    negativeFeatures: z.array(z.string()),
    caveats: z.array(z.string()),
  }),
  provenance: z.object({
    sourceCatalog: nullableString,
    sourceTable: nullableString,
    sourceReference: nullableString,
    sourceReferenceText: nullableString,
    gaiaSourceId: nullableString,
    ticId: nullableString,
  }),
});

const targetsPayloadSchema = z.object({
  schemaVersion: z.string(),
  summary: z.object({
    datasetVersion: z.string(),
    generatedAt: z.string(),
    gitSha: nullableString,
    targetCount: z.number(),
    topTarget: nullableString,
    stellarClassCounts: z.record(z.number()),
    scoreRange: z.object({ min: nullableNumber, max: nullableNumber }),
    topTargets: z.array(
      z.object({
        rank: nullableNumber,
        planetName: z.string(),
        score: nullableNumber,
        stellarClass: nullableString,
        distancePc: nullableNumber,
      }),
    ),
    scientificGuardrail: z.string(),
  }),
  source: z.object({
    rankingCsvPath: z.string(),
    sourceManifestPath: nullableString,
    sourceManifest: z.unknown(),
  }),
  targets: z.array(targetSchema),
});

const manifestSchema = z.object({
  schemaVersion: z.string(),
  datasetVersion: z.string(),
  generatedAt: z.string(),
  gitSha: nullableString,
  rowCount: z.number(),
  topTarget: nullableString,
  source: z.object({
    rankingCsvPath: z.string(),
    sourceManifestPath: nullableString,
    rankingCsvChecksumSha256: z.string(),
  }),
  artifacts: z.object({
    targets: z.object({
      path: z.string(),
      checksumSha256: z.string(),
    }),
  }),
  scientificGuardrail: z.string(),
  columns: z.array(z.string()),
});

async function readJson(relativePath: string): Promise<unknown> {
  const absolutePath = path.join(process.cwd(), "public", "data", relativePath);
  return JSON.parse(await readFile(absolutePath, "utf-8"));
}

export async function getFrontendData(): Promise<{
  payload: FrontendTargetsPayload;
  manifest: FrontendManifest;
}> {
  const [payloadJson, manifestJson] = await Promise.all([
    readJson("targets_v0.1.json"),
    readJson("manifest.json"),
  ]);
  return {
    payload: targetsPayloadSchema.parse(payloadJson) as FrontendTargetsPayload,
    manifest: manifestSchema.parse(manifestJson) as FrontendManifest,
  };
}
