from pathlib import Path


PACKAGE_ROOT = Path(__file__).resolve().parent
SRC_ROOT = PACKAGE_ROOT.parent
PROJECT_ROOT = SRC_ROOT.parent

DATA_RAW_PATH = PROJECT_ROOT / "data" / "raw" / "superstore.csv"
DATA_PROCESSED_PATH = PROJECT_ROOT / "data" / "processed" / "superstore_clean.csv"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
PDF_REPORT_PATH = REPORTS_DIR / "sales_summary_report.pdf"

CHART_FILE_NAMES = {
    "monthly_sales": "chart1_monthly_sales.png",
    "sales_by_category": "chart2_sales_by_category.png",
    "profit_by_subcategory": "chart3_profit_by_subcategory.png",
    "top_states": "chart4_top_states.png",
    "discount_vs_profit": "chart5_discount_vs_profit.png",
    "sales_by_segment": "chart6_sales_by_segment.png",
}
