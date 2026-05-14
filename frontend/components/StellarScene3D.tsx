"use client";

import { OrbitControls, Stars } from "@react-three/drei";
import { Canvas, useFrame } from "@react-three/fiber";
import { useEffect, useMemo, useRef, useState } from "react";
import type { Group } from "three";

import type { TargetRecord } from "@/lib/types";
import { formatScore } from "@/lib/target-utils";

function markerPosition(target: TargetRecord, index: number): [number, number, number] {
  const distance = target.observability.distancePc ?? 18;
  const score = target.scores.final ?? 0.5;
  const angle = index * 2.399963229728653;
  const radius = Math.min(12, Math.max(3, Math.log2(distance + 2) * 2.2));
  return [
    Math.cos(angle) * radius,
    (score - 0.55) * 14,
    Math.sin(angle) * radius,
  ];
}

function MarkerCloud({
  targets,
  selectedId,
  onSelect,
}: {
  targets: TargetRecord[];
  selectedId: string | null;
  onSelect: (target: TargetRecord) => void;
}) {
  const groupRef = useRef<Group>(null);

  useFrame((_, delta) => {
    if (groupRef.current) {
      groupRef.current.rotation.y += delta * 0.045;
    }
  });

  return (
    <group ref={groupRef}>
      {targets.slice(0, 42).map((target, index) => {
        const selected = selectedId === target.id;
        const score = target.scores.final ?? 0.4;
        return (
          <mesh
            key={target.id}
            onClick={(event) => {
              event.stopPropagation();
              onSelect(target);
            }}
            position={markerPosition(target, index)}
          >
            <sphereGeometry args={[selected ? 0.22 : 0.12 + score * 0.08, 24, 24]} />
            <meshStandardMaterial
              color={selected ? "#f4b44e" : target.star.stellarClass === "K" ? "#ffd88a" : "#7ee8fa"}
              emissive={selected ? "#f4b44e" : "#1f9db8"}
              emissiveIntensity={selected ? 1.2 : 0.38}
              roughness={0.35}
            />
          </mesh>
        );
      })}
    </group>
  );
}

function StaticMap({
  targets,
  selectedId,
  onSelect,
}: {
  targets: TargetRecord[];
  selectedId: string | null;
  onSelect: (target: TargetRecord) => void;
}) {
  return (
    <div className="stellar-static-map" role="img" aria-label="Static stellar map fallback">
      {targets.slice(0, 24).map((target, index) => {
        const selected = selectedId === target.id;
        const left = 12 + ((index * 37) % 78);
        const top = 16 + ((index * 53) % 68);
        return (
          <button
            aria-label={`Select ${target.planetName}`}
            className={selected ? "static-star selected" : "static-star"}
            key={target.id}
            onClick={() => onSelect(target)}
            style={{ left: `${left}%`, top: `${top}%` }}
            type="button"
          >
            <span>{formatScore(target.scores.final)}</span>
          </button>
        );
      })}
    </div>
  );
}

export function StellarScene3D({
  targets,
  selectedId,
  onSelect,
}: {
  targets: TargetRecord[];
  selectedId: string | null;
  onSelect: (target: TargetRecord) => void;
}) {
  const [reducedMotion, setReducedMotion] = useState(false);
  const topTargets = useMemo(() => targets.slice(0, 60), [targets]);

  useEffect(() => {
    const query = window.matchMedia("(prefers-reduced-motion: reduce)");
    setReducedMotion(query.matches);
    const handleChange = () => setReducedMotion(query.matches);
    query.addEventListener("change", handleChange);
    return () => query.removeEventListener("change", handleChange);
  }, []);

  if (reducedMotion) {
    return <StaticMap onSelect={onSelect} selectedId={selectedId} targets={topTargets} />;
  }

  return (
    <div className="stellar-scene" id="stellar-map">
      <Canvas
        camera={{ position: [0, 7, 18], fov: 48 }}
        dpr={[1, 1.75]}
        gl={{ antialias: true, preserveDrawingBuffer: true }}
      >
        <color attach="background" args={["#06080d"]} />
        <ambientLight intensity={0.34} />
        <pointLight color="#7ee8fa" intensity={1.6} position={[4, 4, 7]} />
        <pointLight color="#f4b44e" intensity={1.1} position={[-7, -3, -4]} />
        <Stars count={1700} depth={42} factor={3.6} fade radius={62} saturation={0.1} speed={0.2} />
        <MarkerCloud onSelect={onSelect} selectedId={selectedId} targets={topTargets} />
        <OrbitControls
          autoRotate
          autoRotateSpeed={0.28}
          enablePan={false}
          enableZoom={false}
          maxPolarAngle={Math.PI * 0.78}
          minPolarAngle={Math.PI * 0.25}
        />
      </Canvas>
    </div>
  );
}
