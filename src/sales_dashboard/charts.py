from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from .config import CHART_FILE_NAMES, FIGURES_DIR



def configure_plot_style() -> None:
    sns.set_theme(style="whitegrid", palette="muted")
    plt.rcParams["figure.figsize"] = (10, 5)
    plt.rcParams["font.family"] = "DejaVu Sans"



def _save_figure(fig: plt.Figure, output_path: Path | str | None) -> Path | None:
    if output_path is None:
        return None
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=150, bbox_inches="tight")
    return target



def build_monthly_sales_chart(df: pd.DataFrame, output_path: Path | str | None = None) -> plt.Figure:
    configure_plot_style()
    monthly_sales = (
        df.assign(Period=df["Order Date"].dt.to_period("M").astype(str))
        .groupby("Period", as_index=False)["Sales"]
        .sum()
    )

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(monthly_sales["Period"], monthly_sales["Sales"], marker="o", linewidth=2, color="#2563EB", markersize=4)
    ax.fill_between(range(len(monthly_sales)), monthly_sales["Sales"], alpha=0.12, color="#2563EB")
    ax.set_title("Monthly Sales Trend", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales ($)")
    ax.tick_params(axis="x", rotation=45)
    ax.set_xticks(range(0, len(monthly_sales), 3))
    ax.set_xticklabels(monthly_sales["Period"][::3])
    _save_figure(fig, output_path)
    return fig



def build_sales_by_category_chart(df: pd.DataFrame, output_path: Path | str | None = None) -> plt.Figure:
    configure_plot_style()
    category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=True)

    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.barh(category_sales.index, category_sales.values, color=["#93C5FD", "#3B82F6", "#1D4ED8"])
    ax.bar_label(bars, fmt="$%.0f", padding=5)
    ax.set_title("Total Sales by Category", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Sales ($)")
    _save_figure(fig, output_path)
    return fig



def build_profit_by_subcategory_chart(df: pd.DataFrame, output_path: Path | str | None = None) -> plt.Figure:
    configure_plot_style()
    sub_profit = df.groupby("Sub-Category")["Profit"].sum().sort_values(ascending=False)
    colors = ["#16A34A" if value >= 0 else "#DC2626" for value in sub_profit.values]

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.bar(sub_profit.index, sub_profit.values, color=colors)
    ax.axhline(0, color="black", linewidth=0.8, linestyle="--")
    ax.set_title("Profit by Sub-Category", fontsize=13, fontweight="bold", pad=15)
    ax.set_ylabel("Profit ($)")
    ax.tick_params(axis="x", rotation=45)
    _save_figure(fig, output_path)
    return fig



def build_top_states_chart(df: pd.DataFrame, output_path: Path | str | None = None) -> plt.Figure:
    configure_plot_style()
    state_sales = df.groupby("State")["Sales"].sum().sort_values(ascending=False).head(10)

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(state_sales.index, state_sales.values, color=sns.color_palette("Blues_r", 10))
    ax.bar_label(bars, fmt="$%.0f", rotation=45, padding=3, fontsize=8)
    ax.set_title("Top 10 States by Sales", fontsize=14, fontweight="bold", pad=15)
    ax.set_ylabel("Sales ($)")
    ax.tick_params(axis="x", rotation=45)
    _save_figure(fig, output_path)
    return fig



def build_discount_vs_profit_chart(df: pd.DataFrame, output_path: Path | str | None = None) -> plt.Figure:
    configure_plot_style()
    fig, ax = plt.subplots(figsize=(9, 5))
    scatter = ax.scatter(
        df["Discount"],
        df["Profit"],
        alpha=0.4,
        c=df["Profit"],
        cmap="RdYlGn",
        edgecolors="none",
        s=18,
    )
    plt.colorbar(scatter, ax=ax, label="Profit ($)")
    ax.axhline(0, color="black", linewidth=0.8, linestyle="--")
    ax.set_title("Discount vs Profit Impact", fontsize=13, fontweight="bold", pad=15)
    ax.set_xlabel("Discount")
    ax.set_ylabel("Profit ($)")
    _save_figure(fig, output_path)
    return fig



def build_sales_by_segment_chart(df: pd.DataFrame, output_path: Path | str | None = None) -> plt.Figure:
    configure_plot_style()
    segment_sales = df.groupby("Segment")["Sales"].sum()

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.pie(
        segment_sales.values,
        labels=segment_sales.index,
        autopct="%1.1f%%",
        colors=["#2563EB", "#16A34A", "#F59E0B"],
        startangle=140,
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )
    ax.set_title("Sales Distribution by Segment", fontsize=13, fontweight="bold", pad=15)
    _save_figure(fig, output_path)
    return fig



def export_all_charts(df: pd.DataFrame, output_dir: Path | str = FIGURES_DIR) -> list[Path]:
    target_dir = Path(output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)

    chart_builders = [
        (build_monthly_sales_chart, CHART_FILE_NAMES["monthly_sales"]),
        (build_sales_by_category_chart, CHART_FILE_NAMES["sales_by_category"]),
        (build_profit_by_subcategory_chart, CHART_FILE_NAMES["profit_by_subcategory"]),
        (build_top_states_chart, CHART_FILE_NAMES["top_states"]),
        (build_discount_vs_profit_chart, CHART_FILE_NAMES["discount_vs_profit"]),
        (build_sales_by_segment_chart, CHART_FILE_NAMES["sales_by_segment"]),
    ]

    saved_paths: list[Path] = []
    for builder, file_name in chart_builders:
        fig = builder(df, target_dir / file_name)
        plt.close(fig)
        saved_paths.append(target_dir / file_name)

    return saved_paths
