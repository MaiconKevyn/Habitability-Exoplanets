from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_DIR = PROJECT_ROOT / "configs"
DATA_DIR = PROJECT_ROOT / "data"
DOCS_DIR = PROJECT_ROOT / "docs"
INTERIM_DATA_DIR = DATA_DIR / "interim"
MODELS_DIR = PROJECT_ROOT / "models"
PAPER_DIR = PROJECT_ROOT / "paper"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
QUERIES_DIR = PROJECT_ROOT / "queries"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
