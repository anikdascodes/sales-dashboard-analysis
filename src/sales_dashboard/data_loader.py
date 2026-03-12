from __future__ import annotations

from pathlib import Path

import pandas as pd

from .config import DATA_PROCESSED_PATH, DATA_RAW_PATH



def load_sales_data(path: Path | str = DATA_RAW_PATH) -> pd.DataFrame:
    return pd.read_csv(path, encoding="latin-1")



def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned["Order Date"] = pd.to_datetime(cleaned["Order Date"], format="%m/%d/%Y")
    cleaned["Ship Date"] = pd.to_datetime(cleaned["Ship Date"], format="%m/%d/%Y")
    cleaned = cleaned.drop_duplicates().sort_values("Order Date").reset_index(drop=True)

    cleaned["Year"] = cleaned["Order Date"].dt.year
    cleaned["Month"] = cleaned["Order Date"].dt.month
    cleaned["Month Name"] = cleaned["Order Date"].dt.strftime("%b")
    cleaned["Quarter"] = cleaned["Order Date"].dt.to_period("Q").astype(str)
    cleaned["Ship Days"] = (cleaned["Ship Date"] - cleaned["Order Date"]).dt.days

    return cleaned



def save_processed_data(df: pd.DataFrame, path: Path | str = DATA_PROCESSED_PATH) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(target, index=False)
    return target
