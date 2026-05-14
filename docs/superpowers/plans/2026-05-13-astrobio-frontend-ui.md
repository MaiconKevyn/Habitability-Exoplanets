# AstroBio Frontend UI Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the first professional Next.js frontend described in `FRONTEND_GOAL.md`, backed by exported pipeline artifacts.

**Architecture:** Keep the Python ranking pipeline as the source of truth and add a separate `frontend/` Next.js app. A Python exporter converts `reports/ranked_targets_v0.1.csv` into validated browser-ready JSON plus a dataset manifest. The UI loads those static artifacts, then provides ranked exploration, target detail, scientific charts, and a lazy-loaded 3D stellar scene.

**Tech Stack:** Python, pandas, pytest, Next.js, React, TypeScript, Tailwind CSS, Zod, TanStack Table, React Three Fiber, Three.js, Lucide, Vitest, Testing Library, Playwright.

---

### Task 1: Frontend Data Export

**Files:**
- Create: `scripts/export_frontend_data.py`
- Create: `tests/test_frontend_export.py`
- Modify: `Makefile`

- [ ] Write a failing pytest that proves a ranking CSV can be converted into JSON-safe target records and a manifest.
- [ ] Run `./.venv/bin/python -m pytest tests/test_frontend_export.py -q` and confirm the failure is caused by the missing exporter.
- [ ] Implement `build_payload()` and `export_frontend_data()` in `scripts/export_frontend_data.py`.
- [ ] Add `make frontend-data`.
- [ ] Run the exporter against `reports/ranked_targets_v0.1.csv`.
- [ ] Re-run the pytest and confirm it passes.

### Task 2: Next.js Frontend Scaffold

**Files:**
- Create: `frontend/package.json`
- Create: `frontend/tsconfig.json`
- Create: `frontend/next.config.ts`
- Create: `frontend/postcss.config.mjs`
- Create: `frontend/app/layout.tsx`
- Create: `frontend/app/page.tsx`
- Create: `frontend/app/globals.css`
- Create: `frontend/vitest.config.ts`
- Create: `frontend/tests/target-utils.test.ts`

- [ ] Write a failing Vitest test for filtering, score formatting, and target selection utilities.
- [ ] Run `npm test -- --run` from `frontend/` and confirm the failure is caused by missing utilities.
- [ ] Add the Next.js scaffold and install dependencies.
- [ ] Implement the tested utility functions.
- [ ] Re-run Vitest and confirm it passes.

### Task 3: Scientific Explorer UI

**Files:**
- Create: `frontend/lib/data.ts`
- Create: `frontend/lib/target-utils.ts`
- Create: `frontend/components/AstroBioDashboard.tsx`
- Create: `frontend/components/TargetExplorer.tsx`
- Create: `frontend/components/TargetDetail.tsx`
- Create: `frontend/components/ScoreBreakdown.tsx`
- Create: `frontend/components/CandidateFunnelChart.tsx`
- Create: `frontend/components/DataStatusBar.tsx`

- [ ] Load and validate `frontend/public/data/targets_v0.1.json` and `frontend/public/data/manifest.json`.
- [ ] Render mission overview, ranking filters, virtualized table, target detail, score breakdown, funnel chart, and dataset status.
- [ ] Keep scientific guardrails visible: ranking is prioritization, not habitability or life detection.

### Task 4: Astronomy Visual System

**Files:**
- Create: `frontend/components/StellarScene3D.tsx`
- Modify: `frontend/app/globals.css`
- Modify: `frontend/components/AstroBioDashboard.tsx`

- [ ] Add a lazy-loaded React Three Fiber scene with stellar markers for top candidates.
- [ ] Add reduced-motion and mobile-friendly fallbacks.
- [ ] Implement the astronomy theme with dense scientific panels, coordinate grids, spectral accents, and stable responsive dimensions.

### Task 5: Verification And Documentation

**Files:**
- Modify: `README.md`
- Modify: `FRONTEND_GOAL.md`

- [ ] Document frontend commands and generated artifacts.
- [ ] Run `./.venv/bin/python -m pytest tests/test_frontend_export.py -q`.
- [ ] Run `npm run lint`, `npm run test -- --run`, and `npm run build` inside `frontend/`.
- [ ] Start the dev server and verify the local URL.
- [ ] Audit the implemented files against every explicit requirement in `FRONTEND_GOAL.md`.
