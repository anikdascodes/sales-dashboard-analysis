from __future__ import annotations

import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from sales_dashboard.config import DATA_RAW_PATH
from sales_dashboard.data_loader import clean_sales_data, load_sales_data


class DataLoaderTests(unittest.TestCase):
    def test_load_sales_data_reads_expected_shape(self) -> None:
        df = load_sales_data(DATA_RAW_PATH)
        self.assertEqual(df.shape, (9994, 21))

    def test_clean_sales_data_adds_expected_columns(self) -> None:
        raw_df = load_sales_data(DATA_RAW_PATH)
        cleaned_df = clean_sales_data(raw_df)

        for column in ["Year", "Month", "Month Name", "Quarter", "Ship Days"]:
            self.assertIn(column, cleaned_df.columns)

        self.assertFalse(cleaned_df.duplicated().any())
        self.assertEqual(cleaned_df["Order Date"].min().date().isoformat(), "2014-01-03")
        self.assertEqual(cleaned_df["Order Date"].max().date().isoformat(), "2017-12-30")
        self.assertTrue((cleaned_df["Ship Days"] >= 0).all())


if __name__ == "__main__":
    unittest.main()
