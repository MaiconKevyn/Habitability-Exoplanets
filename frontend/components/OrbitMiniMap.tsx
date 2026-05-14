import type { TargetRecord } from "@/lib/types";

export function OrbitMiniMap({ target }: { target: TargetRecord }) {
  const radius = Math.min(72, Math.max(24, (target.physical.semiMajorAxisAu ?? 0.08) * 520));
  const planetX = 96 + radius;

  return (
    <svg className="orbit-mini-map" viewBox="0 0 192 192" role="img" aria-label="Simple orbital context">
      <defs>
        <radialGradient id="stellar-glow" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#fff4cf" />
          <stop offset="55%" stopColor="#f4b44e" stopOpacity="0.65" />
          <stop offset="100%" stopColor="#f4b44e" stopOpacity="0" />
        </radialGradient>
      </defs>
      <circle cx="96" cy="96" r="14" fill="url(#stellar-glow)" />
      <circle cx="96" cy="96" r={radius} fill="none" stroke="rgba(126, 232, 250, 0.42)" />
      <circle cx={planetX} cy="96" r="5.5" fill="#7ee8fa" />
      <line x1="96" y1="96" x2={planetX} y2="96" stroke="rgba(255, 255, 255, 0.18)" />
      <text x="16" y="174">
        {target.physical.semiMajorAxisAu ? `${target.physical.semiMajorAxisAu} AU` : "No orbit data"}
      </text>
    </svg>
  );
}
