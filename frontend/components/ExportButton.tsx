import { Download } from "lucide-react";

export function ExportButton() {
  return (
    <a className="icon-button" href="/data/targets_v0.1.json" download>
      <Download size={16} aria-hidden="true" />
      Export JSON
    </a>
  );
}
