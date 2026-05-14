"use client";

import dynamic from "next/dynamic";
import { useEffect, useMemo, useState } from "react";
import { Database, RotateCcw, Search, SlidersHorizontal } from "lucide-react";

import type { FrontendManifest, FrontendTargetsPayload, TargetFilters, TargetRecord } from "@/lib/types";
import {
  buildScoreHistogram,
  filterTargets,
  formatMetric,
  formatScore,
  getStellarClasses,
  selectInitialTarget,
} from "@/lib/target-utils";

import { AppShell } from "./AppShell";
import { CandidateFunnelChart } from "./CandidateFunnelChart";
import { DataStatusBar } from "./DataStatusBar";
import { ExportButton } from "./ExportButton";
import { MethodologyPanel } from "./MethodologyPanel";
import { TargetDetail } from "./TargetDetail";
import { TargetExplorer } from "./TargetExplorer";

const StellarScene3D = dynamic(
  () => import("./StellarScene3D").then((module) => module.StellarScene3D),
  {
    ssr: false,
    loading: () => <div className="stellar-scene-loading">Loading stellar map</div>,
  },
);

function StatTile({
  label,
  value,
  detail,
}: {
  label: string;
  value: string;
  detail: string;
}) {
  return (
    <article className="stat-tile">
      <span>{label}</span>
      <strong className="mono">{value}</strong>
      <p>{detail}</p>
    </article>
  );
}

function buildDefaultFilters(maxDistancePc: number): TargetFilters {
  return {
    query: "",
    stellarClass: "all",
    minScore: 0,
    maxDistancePc,
    qualityOnly: false,
  };
}

function readFiltersFromUrl(defaultFilters: TargetFilters): TargetFilters {
  if (typeof window === "undefined") {
    return defaultFilters;
  }
  const params = new URLSearchParams(window.location.search);
  return {
    query: params.get("q") ?? defaultFilters.query,
    stellarClass: params.get("class") ?? defaultFilters.stellarClass,
    minScore: Number(params.get("score") ?? defaultFilters.minScore),
    maxDistancePc: Number(params.get("distance") ?? defaultFilters.maxDistancePc),
    qualityOnly: params.get("quality") === "1",
  };
}

function syncFiltersToUrl(filters: TargetFilters, defaultFilters: TargetFilters) {
  const params = new URLSearchParams();
  if (filters.query) {
    params.set("q", filters.query);
  }
  if (filters.stellarClass !== defaultFilters.stellarClass) {
    params.set("class", filters.stellarClass);
  }
  if (filters.minScore !== defaultFilters.minScore) {
    params.set("score", filters.minScore.toString());
  }
  if (filters.maxDistancePc !== defaultFilters.maxDistancePc) {
    params.set("distance", filters.maxDistancePc.toString());
  }
  if (filters.qualityOnly) {
    params.set("quality", "1");
  }
  const query = params.toString();
  window.history.replaceState(null, "", `${window.location.pathname}${query ? `?${query}` : ""}`);
}

function ScoreHistogram({ targets }: { targets: TargetRecord[] }) {
  const bins = buildScoreHistogram(targets, 8);
  const maxCount = Math.max(...bins.map((bin) => bin.count), 1);

  return (
    <div className="score-histogram" aria-label="Score distribution">
      {bins.map((bin) => (
        <div className="histogram-bin" key={bin.label}>
          <span style={{ height: `${Math.max(4, (bin.count / maxCount) * 100)}%` }} />
          <small className="mono">{bin.label}</small>
        </div>
      ))}
    </div>
  );
}

export function AstroBioDashboard({
  payload,
  manifest,
}: {
  payload: FrontendTargetsPayload;
  manifest: FrontendManifest;
}) {
  const targets = payload.targets;
  const maxDistancePc = useMemo(
    () =>
      Math.ceil(
        Math.max(
          ...targets.map((target) => target.observability.distancePc ?? 0).filter(Boolean),
          1,
        ),
      ),
    [targets],
  );
  const defaultFilters = useMemo(() => buildDefaultFilters(maxDistancePc), [maxDistancePc]);
  const [filters, setFilters] = useState<TargetFilters>(defaultFilters);
  const [selectedId, setSelectedId] = useState<string | null>(selectInitialTarget(targets)?.id ?? null);

  useEffect(() => {
    setFilters(readFiltersFromUrl(defaultFilters));
  }, [defaultFilters]);

  const filteredTargets = useMemo(() => filterTargets(targets, filters), [targets, filters]);
  const selectedTarget = useMemo(
    () => filteredTargets.find((target) => target.id === selectedId) ?? filteredTargets[0] ?? null,
    [filteredTargets, selectedId],
  );
  const stellarClasses = useMemo(() => getStellarClasses(targets), [targets]);

  useEffect(() => {
    syncFiltersToUrl(filters, defaultFilters);
  }, [filters, defaultFilters]);

  useEffect(() => {
    if (selectedTarget && selectedTarget.id !== selectedId) {
      setSelectedId(selectedTarget.id);
    }
  }, [selectedId, selectedTarget]);

  const handleSelect = (target: TargetRecord) => setSelectedId(target.id);
  const topTarget = targets[0];

  return (
    <AppShell>
      <section className="mission-hero" id="mission">
        <div className="hero-copy">
          <span className="section-kicker">M/K exoplanet target prioritization</span>
          <h1>AstroBio Target Intelligence</h1>
          <p>
            A mission-grade atlas for ranking potentially temperate exoplanets with explainable
            scores, uncertainty context, and reproducible data provenance.
          </p>
          <div className="hero-actions">
            <a className="primary-button" href="#explorer">
              <Database size={16} aria-hidden="true" />
              Open explorer
            </a>
            <ExportButton />
          </div>
        </div>

        <div className="hero-visual" aria-label="Top target stellar context">
          <StellarScene3D onSelect={handleSelect} selectedId={selectedId} targets={targets} />
          <div className="scene-readout">
            <span>Top candidate</span>
            <strong>{topTarget?.planetName ?? "No data"}</strong>
            <small className="mono">{formatScore(topTarget?.scores.final)}</small>
          </div>
        </div>
      </section>

      <DataStatusBar manifest={manifest} summary={payload.summary} />

      <section className="stats-grid" aria-label="Mission summary">
        <StatTile
          detail="Static frontend artifact generated from the ranking CSV"
          label="Targets"
          value={payload.summary.targetCount.toString()}
        />
        <StatTile
          detail="Current maximum score in the generated ranking"
          label="Score ceiling"
          value={formatScore(payload.summary.scoreRange.max)}
        />
        <StatTile
          detail="Nearest high-priority object in the board"
          label="Nearest selected class"
          value={formatMetric(topTarget?.observability.distancePc ?? null, "pc")}
        />
        <StatTile
          detail="Ranking output only; no life-detection claim"
          label="Guardrail"
          value="Follow-up"
        />
      </section>

      <section className="workbench">
        <aside className="filter-panel" aria-label="Target filters">
          <div className="section-heading compact-heading">
            <span className="section-kicker">Controls</span>
            <h2>Filter matrix</h2>
          </div>
          <label className="control-label">
            <span>
              <Search size={15} aria-hidden="true" />
              Search
            </span>
            <input
              onChange={(event) => setFilters((current) => ({ ...current, query: event.target.value }))}
              placeholder="Planet or host star"
              type="search"
              value={filters.query}
            />
          </label>
          <label className="control-label">
            <span>Stellar class</span>
            <select
              onChange={(event) =>
                setFilters((current) => ({ ...current, stellarClass: event.target.value }))
              }
              value={filters.stellarClass}
            >
              <option value="all">All classes</option>
              {stellarClasses.map((stellarClass) => (
                <option key={stellarClass} value={stellarClass}>
                  {stellarClass}
                </option>
              ))}
            </select>
          </label>
          <label className="control-label">
            <span>Minimum score</span>
            <input
              max="1"
              min="0"
              onChange={(event) =>
                setFilters((current) => ({ ...current, minScore: Number(event.target.value) }))
              }
              step="0.01"
              type="range"
              value={filters.minScore}
            />
            <strong className="mono">{formatScore(filters.minScore)}</strong>
          </label>
          <label className="control-label">
            <span>Maximum distance</span>
            <input
              max={maxDistancePc}
              min="1"
              onChange={(event) =>
                setFilters((current) => ({ ...current, maxDistancePc: Number(event.target.value) }))
              }
              step="1"
              type="range"
              value={filters.maxDistancePc}
            />
            <strong className="mono">{filters.maxDistancePc} pc</strong>
          </label>
          <label className="toggle-control">
            <input
              checked={filters.qualityOnly}
              onChange={(event) =>
                setFilters((current) => ({ ...current, qualityOnly: event.target.checked }))
              }
              type="checkbox"
            />
            <span>High-confidence only</span>
          </label>
          <button className="secondary-button" onClick={() => setFilters(defaultFilters)} type="button">
            <RotateCcw size={15} aria-hidden="true" />
            Reset filters
          </button>
        </aside>

        <div className="explorer-stack">
          <TargetExplorer
            onSelect={handleSelect}
            selectedId={selectedTarget?.id ?? null}
            targets={filteredTargets}
          />
          <section className="analysis-row" aria-label="Analysis charts">
            <article className="analysis-panel">
              <div className="section-heading compact-heading">
                <span className="section-kicker">Distribution</span>
                <h2>Priority scores</h2>
              </div>
              <ScoreHistogram targets={filteredTargets} />
            </article>
            <article className="analysis-panel">
              <div className="section-heading compact-heading">
                <span className="section-kicker">Funnel</span>
                <h2>Shortlist shape</h2>
              </div>
              <CandidateFunnelChart targets={filteredTargets} />
            </article>
          </section>
        </div>

        <TargetDetail target={selectedTarget} />
      </section>

      <MethodologyPanel manifest={manifest} summary={payload.summary} />

      <section className="guardrail-strip" aria-label="Scientific guardrail">
        <SlidersHorizontal size={18} aria-hidden="true" />
        <p>{payload.summary.scientificGuardrail}</p>
      </section>
    </AppShell>
  );
}
