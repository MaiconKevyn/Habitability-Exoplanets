from pathlib import Path

import pandas as pd
from sklearn.utils import resample

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DEFAULT_CONFIRMED_PATH = DATA_DIR / "confirmed.csv"
DEFAULT_CATALOG_PATH = DATA_DIR / "phl_exoplanet_catalog_2019.csv"


def _resolve_data_path(filepath):
    path = Path(filepath)
    if path.is_absolute():
        return path
    return PROJECT_ROOT / path


def _drop_sparse_columns(df, missing_threshold=0.4):
    missing_ratio = df.isna().mean()
    return df.drop(columns=missing_ratio[missing_ratio > missing_threshold].index)


def _require_columns(df, columns, dataset_name):
    missing = [column for column in columns if column not in df.columns]
    if missing:
        missing_list = ", ".join(missing)
        raise ValueError(f"{dataset_name} is missing required column(s): {missing_list}")


def load_confirmed_data(filepath=DEFAULT_CONFIRMED_PATH):
    confirmed_df = pd.read_csv(_resolve_data_path(filepath), comment="#")
    _require_columns(confirmed_df, ["default_flag"], "NASA confirmed planets data")

    default_parameters = confirmed_df[confirmed_df["default_flag"] == 1].copy()
    return _drop_sparse_columns(default_parameters)


def load_catalog_data(filepath=DEFAULT_CATALOG_PATH):
    catalog_df = pd.read_csv(_resolve_data_path(filepath))
    _require_columns(catalog_df, ["P_HABITABLE"], "PHL exoplanet catalog")
    return catalog_df


def balance_dataset(df, target_col="P_HABITABLE", random_state=12345):
    _require_columns(df, [target_col], "dataset to balance")

    no = df[df[target_col] == 0]
    yes_cons = df[df[target_col] == 1]
    yes_opti = df[df[target_col] == 2]

    yes_cons_oversampled = resample(
        yes_cons,
        replace=True,
        n_samples=len(no),
        random_state=random_state,
    )
    yes_opti_oversampled = resample(
        yes_opti,
        replace=True,
        n_samples=len(no),
        random_state=random_state,
    )

    oversampled = pd.concat([no, yes_cons_oversampled, yes_opti_oversampled])
    return oversampled
