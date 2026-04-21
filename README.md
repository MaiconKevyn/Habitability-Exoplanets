# Habitability-Exoplanets 🪐

A data analysis project focused on understanding the habitability indicators of exoplanets. The dataset is sourced and organized from a public exoplanet catalog. 

Originally developed as an exploratory Jupyter Notebook, the codebase has been completely refactored into modular, production-ready Python scripts to ensure better maintainability, scalability, and adherence to software engineering best practices.

## 📁 Project Structure

- `data/`: Contains the raw dataset files (`.csv`, `.tab`, etc.).
- `src/`: Contains the core Python scripts for data processing and visualization.
    - `data_loader.py`: Handles data ingestion, cleaning, and dataset balancing (oversampling).
    - `visualizations.py`: Houses all the plotting logic using Matplotlib, Seaborn, and Plotly.
    - `main.py`: The main entry point that orchestrates the data pipeline and generates visualizations.
- `requirements.txt`: Lists all Python dependencies required to run the project.

## 🚀 Getting Started

Follow these steps to set up and run the analysis on your local machine.

### 1. Create a Virtual Environment (Recommended)
It is highly recommended to use a virtual environment to manage dependencies.
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies
Install the required Python packages using `pip`:
```bash
pip install -r requirements.txt
```

### 3. Run the Analysis
Execute the main script from the root directory of the project:
```bash
PYTHONPATH=. python src/main.py
```
