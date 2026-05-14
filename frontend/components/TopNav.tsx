import { Activity, Database, Orbit, Telescope } from "lucide-react";

export function TopNav() {
  return (
    <header className="top-nav">
      <a className="brand-mark" href="#mission" aria-label="AstroBio Target Intelligence home">
        <span className="brand-emblem" aria-hidden="true">
          <Orbit size={18} />
        </span>
        <span>
          <span className="brand-kicker">AstroBio</span>
          <span className="brand-title">Target Intelligence</span>
        </span>
      </a>
      <nav className="nav-links" aria-label="Primary sections">
        <a href="#explorer">
          <Database size={15} />
          Explorer
        </a>
        <a href="#methodology">
          <Activity size={15} />
          Method
        </a>
        <a href="#stellar-map">
          <Telescope size={15} />
          Map
        </a>
      </nav>
    </header>
  );
}
