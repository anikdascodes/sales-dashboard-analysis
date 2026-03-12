# Sales Dashboard Analysis

Portfolio-ready sales analysis project built on the Superstore dataset using Python, Jupyter, Matplotlib, Seaborn, and ReportLab.

## Project Outcome
This project analyzes 9,994 sales records from 2014 to 2017 and delivers:
- A fully executed Jupyter notebook
- Six exported charts
- A processed CSV for reuse
- A PDF summary report

## Key Metrics
- Total Sales: $2,297,200.86
- Total Profit: $286,397.02
- Total Orders: 5,009
- Average Discount: 15.62%
- Profit Margin: 12.47%
- Negative Profit Rows: 1,871

## Key Findings
- Technology leads total sales and also posts the strongest profit margin.
- Tables and Bookcases are the weakest sub-categories by profit.
- California and New York contribute 33.5% of total sales together.
- Orders with discounts of 30% or more are unprofitable 96.8% of the time.
- Consumer drives the most sales, while Home Office has the best profit margin.
- 2017 Q4 is the strongest quarter in the dataset.

## Project Structure
```text
sales-dashboard-analysis/
├── data/
│   ├── raw/superstore.csv
│   └── processed/superstore_clean.csv
├── notebooks/01_sales_analysis.ipynb
├── reports/
│   ├── figures/
│   └── sales_summary_report.pdf
├── src/sales_dashboard/
├── tests/
└── pyproject.toml
```

## Run Locally
1. Open the project folder:
   `cd E:\freelance\sales-dashboard-analysis`
2. Sync the environment:
   `uv sync`
3. Start Jupyter from the project environment:
   `.venv\Scripts\python.exe -m jupyter lab`
4. Open `notebooks/01_sales_analysis.ipynb`

## Test
Run the project sanity tests with:
` .venv\Scripts\python.exe -m unittest discover -s tests -v `

## Visual Preview
### Monthly Sales Trend
![Monthly Sales Trend](reports/figures/chart1_monthly_sales.png)

### Profit by Sub-Category
![Profit by Sub-Category](reports/figures/chart3_profit_by_subcategory.png)

### Discount vs Profit Impact
![Discount vs Profit Impact](reports/figures/chart5_discount_vs_profit.png)

## Deliverables
- Executed notebook: `notebooks/01_sales_analysis.ipynb`
- Processed dataset: `data/processed/superstore_clean.csv`
- Charts: `reports/figures/`
- PDF report: `reports/sales_summary_report.pdf`
