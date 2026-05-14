"use client";

import {
  type ColumnDef,
  flexRender,
  getCoreRowModel,
  getSortedRowModel,
  type SortingState,
  useReactTable,
} from "@tanstack/react-table";
import { useVirtualizer } from "@tanstack/react-virtual";
import { ArrowUpDown } from "lucide-react";
import { useMemo, useRef, useState } from "react";

import type { TargetRecord } from "@/lib/types";
import { formatMetric, formatScore } from "@/lib/target-utils";

const columns: Array<ColumnDef<TargetRecord>> = [
  {
    accessorKey: "rank",
    header: "Rank",
    cell: ({ row }) => <span className="mono">#{row.original.rank ?? "NA"}</span>,
  },
  {
    accessorKey: "planetName",
    header: "Target",
    cell: ({ row }) => (
      <span>
        <strong>{row.original.planetName}</strong>
        <small>{row.original.hostName ?? "Unknown host"}</small>
      </span>
    ),
  },
  {
    accessorFn: (target) => target.star.stellarClass ?? "unknown",
    id: "stellarClass",
    header: "Class",
    cell: ({ row }) => <span className="class-badge">{row.original.star.stellarClass ?? "?"}</span>,
  },
  {
    accessorFn: (target) => target.observability.distancePc ?? Number.POSITIVE_INFINITY,
    id: "distance",
    header: "Distance",
    cell: ({ row }) => (
      <span className="mono">{formatMetric(row.original.observability.distancePc, "pc")}</span>
    ),
  },
  {
    accessorFn: (target) => target.scores.final ?? 0,
    id: "score",
    header: "Score",
    cell: ({ row }) => (
      <span className="score-cell mono">{formatScore(row.original.scores.final)}</span>
    ),
  },
  {
    accessorFn: (target) => target.quality.flags.length,
    id: "flags",
    header: "Quality",
    cell: ({ row }) => (
      <span className={row.original.quality.flags.length ? "flag-chip warn" : "flag-chip"}>
        {row.original.quality.flags.length || "clear"}
      </span>
    ),
  },
];

export function TargetExplorer({
  targets,
  selectedId,
  onSelect,
}: {
  targets: TargetRecord[];
  selectedId: string | null;
  onSelect: (target: TargetRecord) => void;
}) {
  const [sorting, setSorting] = useState<SortingState>([]);
  const parentRef = useRef<HTMLDivElement>(null);
  const table = useReactTable({
    data: targets,
    columns,
    state: { sorting },
    onSortingChange: setSorting,
    getCoreRowModel: getCoreRowModel(),
    getSortedRowModel: getSortedRowModel(),
  });
  const rows = table.getRowModel().rows;
  const virtualizer = useVirtualizer({
    count: rows.length,
    getScrollElement: () => parentRef.current,
    estimateSize: () => 60,
    overscan: 10,
  });
  const virtualRows = virtualizer.getVirtualItems();
  const totalSize = virtualizer.getTotalSize();
  const headerGroups = table.getHeaderGroups();
  const gridTemplateColumns = useMemo(
    () => "88px minmax(220px, 1.6fr) 86px 140px 112px 108px",
    [],
  );

  return (
    <section className="explorer-panel" id="explorer" aria-labelledby="explorer-title">
      <div className="section-heading compact-heading">
        <span className="section-kicker">Explorer</span>
        <h2 id="explorer-title">Ranked target board</h2>
        <p>{targets.length} visible targets</p>
      </div>

      <div className="target-grid" role="table" aria-label="Ranked exoplanet targets">
        {headerGroups.map((headerGroup) => (
          <div
            className="target-grid-header"
            key={headerGroup.id}
            role="row"
            style={{ gridTemplateColumns }}
          >
            {headerGroup.headers.map((header) => (
              <button
                className="target-grid-head"
                key={header.id}
                onClick={header.column.getToggleSortingHandler()}
                role="columnheader"
                type="button"
              >
                {flexRender(header.column.columnDef.header, header.getContext())}
                <ArrowUpDown size={13} aria-hidden="true" />
              </button>
            ))}
          </div>
        ))}

        <div className="target-grid-body" ref={parentRef}>
          <div className="target-grid-spacer" style={{ height: `${totalSize}px` }}>
            {virtualRows.map((virtualRow) => {
              const row = rows[virtualRow.index];
              const target = row.original;
              return (
                <button
                  aria-selected={selectedId === target.id}
                  className="target-grid-row"
                  key={row.id}
                  onClick={() => onSelect(target)}
                  role="row"
                  style={{
                    gridTemplateColumns,
                    transform: `translateY(${virtualRow.start}px)`,
                  }}
                  type="button"
                >
                  {row.getVisibleCells().map((cell) => (
                    <span key={cell.id} role="cell">
                      {flexRender(cell.column.columnDef.cell, cell.getContext())}
                    </span>
                  ))}
                </button>
              );
            })}
          </div>
        </div>
      </div>
    </section>
  );
}
