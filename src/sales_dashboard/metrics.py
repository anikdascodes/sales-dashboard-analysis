from __future__ import annotations

from typing import Any

import pandas as pd



def _natural_join(items: list[str]) -> str:
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} and {items[1]}"
    return f"{', '.join(items[:-1])}, and {items[-1]}"



def compute_kpis(df: pd.DataFrame) -> dict[str, Any]:
    total_sales = float(df["Sales"].sum())
    total_profit = float(df["Profit"].sum())

    return {
        "total_rows": int(len(df)),
        "total_sales": round(total_sales, 2),
        "total_profit": round(total_profit, 2),
        "total_orders": int(df["Order ID"].nunique()),
        "avg_discount": round(float(df["Discount"].mean()), 4),
        "profit_margin_pct": round((total_profit / total_sales) * 100, 2),
        "negative_profit_rows": int((df["Profit"] < 0).sum()),
        "start_date": df["Order Date"].min().date().isoformat(),
        "end_date": df["Order Date"].max().date().isoformat(),
    }



def build_business_insights(df: pd.DataFrame, kpis: dict[str, Any]) -> list[str]:
    category_profit_margin = (
        df.groupby("Category")[["Sales", "Profit"]]
        .sum()
        .assign(Profit_Margin=lambda frame: (frame["Profit"] / frame["Sales"]) * 100)
        .sort_values("Sales", ascending=False)
    )
    top_sales_category = category_profit_margin.index[0]
    best_margin_category = category_profit_margin["Profit_Margin"].idxmax()

    if top_sales_category == best_margin_category:
        category_insight = (
            f"{top_sales_category} leads both total sales and profit margin, making it the strongest category overall."
        )
    else:
        category_insight = (
            f"{top_sales_category} leads total sales, while {best_margin_category} delivers the strongest profit margin."
        )

    subcategory_profit = df.groupby("Sub-Category")["Profit"].sum().sort_values()
    weakest_subcategories = _natural_join(subcategory_profit.head(2).index.tolist())

    state_sales = df.groupby("State")["Sales"].sum().sort_values(ascending=False)
    top_two_states = state_sales.head(2)
    top_two_share = (top_two_states.sum() / df["Sales"].sum()) * 100
    top_two_state_names = _natural_join(top_two_states.index.tolist())

    high_discount = df[df["Discount"] >= 0.30]
    high_discount_loss_rate = (high_discount["Profit"] < 0).mean() * 100 if not high_discount.empty else 0.0

    segment_performance = (
        df.groupby("Segment")[["Sales", "Profit"]]
        .sum()
        .assign(Profit_Margin=lambda frame: (frame["Profit"] / frame["Sales"]) * 100)
    )
    top_sales_segment = segment_performance["Sales"].idxmax()
    best_margin_segment = segment_performance["Profit_Margin"].idxmax()

    if top_sales_segment == best_margin_segment:
        segment_insight = f"{top_sales_segment} leads both sales contribution and profit margin across customer segments."
    else:
        segment_insight = (
            f"{top_sales_segment} contributes the largest share of sales, while {best_margin_segment} generates the healthiest margin."
        )

    quarter_sales = df.groupby("Quarter")["Sales"].sum()
    strongest_quarter = quarter_sales.idxmax()

    return [
        category_insight,
        f"{weakest_subcategories} are the weakest sub-categories by profit and should be reviewed for pricing and discount strategy.",
        f"{top_two_state_names} together contribute {top_two_share:.1f}% of total sales, making them the most important states to protect.",
        f"Orders discounted by 30% or more are unprofitable {high_discount_loss_rate:.1f}% of the time, marking 30% as a clear margin-risk threshold.",
        segment_insight,
        f"The dataset spans {kpis['start_date']} to {kpis['end_date']}, with {strongest_quarter} standing out as the strongest quarter by sales.",
    ]



def build_recommendations(df: pd.DataFrame, kpis: dict[str, Any]) -> list[str]:
    category_profit_margin = (
        df.groupby("Category")[["Sales", "Profit"]]
        .sum()
        .assign(Profit_Margin=lambda frame: (frame["Profit"] / frame["Sales"]) * 100)
        .sort_values("Sales", ascending=False)
    )
    top_category = category_profit_margin.index[0]

    subcategory_profit = df.groupby("Sub-Category")["Profit"].sum().sort_values()
    weakest_subcategories = _natural_join(subcategory_profit.head(2).index.tolist())

    state_sales = df.groupby("State")["Sales"].sum().sort_values(ascending=False)
    top_state_names = _natural_join(state_sales.head(2).index.tolist())

    high_discount = df[df["Discount"] >= 0.30]
    high_discount_loss_rate = (high_discount["Profit"] < 0).mean() * 100 if not high_discount.empty else 0.0

    return [
        (
            f"Tighten discount approval rules above 30% and require a margin check before launch, since deep-discount orders are unprofitable {high_discount_loss_rate:.1f}% of the time."
        ),
        (
            f"Protect growth in {top_state_names} and continue leaning into {top_category}, which is the strongest category by commercial performance."
        ),
        (
            f"Review pricing, freight, and promotional policy for {weakest_subcategories} to reduce margin leakage and improve category profitability."
        ),
    ]
