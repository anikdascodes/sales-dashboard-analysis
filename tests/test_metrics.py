from __future__ import annotations

import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from sales_dashboard.config import DATA_RAW_PATH
from sales_dashboard.data_loader import clean_sales_data, load_sales_data
from sales_dashboard.metrics import compute_kpis


class MetricTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        raw_df = load_sales_data(DATA_RAW_PATH)
        cls.cleaned_df = clean_sales_data(raw_df)

    def test_compute_kpis_returns_expected_values(self) -> None:
        kpis = compute_kpis(self.cleaned_df)

        self.assertEqual(kpis["total_rows"], 9994)
        self.assertAlmostEqual(kpis["total_sales"], 2297200.86, places=2)
        self.assertAlmostEqual(kpis["total_profit"], 286397.02, places=2)
        self.assertEqual(kpis["total_orders"], 5009)
        self.assertAlmostEqual(kpis["avg_discount"], 0.1562, places=4)
        self.assertAlmostEqual(kpis["profit_margin_pct"], 12.47, places=2)
        self.assertEqual(kpis["negative_profit_rows"], 1871)


if __name__ == "__main__":
    unittest.main()
