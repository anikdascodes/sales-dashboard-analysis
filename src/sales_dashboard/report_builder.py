from __future__ import annotations

from pathlib import Path
from typing import Iterable

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    HRFlowable,
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from .config import PDF_REPORT_PATH

ACCENT = colors.HexColor("#1D4ED8")
TEXT = colors.HexColor("#111827")
MUTED = colors.HexColor("#6B7280")
BORDER = colors.HexColor("#D1D5DB")
SOFT_BLUE = colors.HexColor("#EFF6FF")
SOFT_GREEN = colors.HexColor("#ECFDF5")
SOFT_AMBER = colors.HexColor("#FFFBEB")
SOFT_RED = colors.HexColor("#FEF2F2")

CHART_NOTES = [
    (
        "Monthly Sales Trend",
        "Sales accelerate noticeably in late-year periods, with the strongest spike arriving in 2017 Q4.",
    ),
    (
        "Total Sales by Category",
        "Technology leads revenue generation, while Furniture and Office Supplies remain meaningful secondary contributors.",
    ),
    (
        "Profit by Sub-Category",
        "Tables and Bookcases are the clearest drag on profitability, while Copiers, Phones, and Accessories are major profit drivers.",
    ),
    (
        "Top 10 States by Sales",
        "California and New York dominate the revenue mix, creating a meaningful concentration in a small number of states.",
    ),
    (
        "Discount vs Profit Impact",
        "The scatter plot shows downside risk rising sharply once discounts move into the 30% and above range.",
    ),
    (
        "Sales Distribution by Segment",
        "Consumer accounts for roughly half of revenue, with Corporate providing a strong secondary base and Home Office remaining smaller but efficient.",
    ),
]



def _format_currency(value: float) -> str:
    return f"${value:,.2f}"



def _scaled_image(image_path: Path | str, max_width: float, max_height: float) -> Image:
    image = Image(str(image_path))
    width = float(image.imageWidth)
    height = float(image.imageHeight)
    scale = min(max_width / width, max_height / height)
    image.drawWidth = width * scale
    image.drawHeight = height * scale
    return image



def _footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(doc.leftMargin, 1.35 * cm, A4[0] - doc.rightMargin, 1.35 * cm)
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 8.5)
    canvas.drawString(doc.leftMargin, 0.8 * cm, "Sales Dashboard Analysis | Superstore Dataset")
    canvas.drawRightString(A4[0] - doc.rightMargin, 0.8 * cm, f"Page {doc.page}")
    canvas.restoreState()



def build_pdf_report(
    kpis: dict[str, float | int | str],
    insights: Iterable[str],
    chart_paths: Iterable[Path | str],
    output_path: Path | str = PDF_REPORT_PATH,
    recommendations: Iterable[str] | None = None,
) -> Path:
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(target),
        pagesize=A4,
        leftMargin=1.7 * cm,
        rightMargin=1.7 * cm,
        topMargin=1.6 * cm,
        bottomMargin=1.8 * cm,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "title",
        parent=styles["Title"],
        fontSize=21,
        leading=25,
        fontName="Helvetica-Bold",
        textColor=ACCENT,
        alignment=TA_CENTER,
        spaceAfter=6,
    )
    subtitle_style = ParagraphStyle(
        "subtitle",
        parent=styles["BodyText"],
        fontSize=10,
        leading=12,
        fontName="Helvetica",
        textColor=MUTED,
        alignment=TA_CENTER,
        spaceAfter=14,
    )
    section_style = ParagraphStyle(
        "section",
        parent=styles["Heading2"],
        fontSize=13,
        leading=16,
        fontName="Helvetica-Bold",
        textColor=TEXT,
        spaceBefore=8,
        spaceAfter=6,
    )
    body_style = ParagraphStyle(
        "body",
        parent=styles["BodyText"],
        fontSize=9.5,
        leading=12,
        textColor=TEXT,
        alignment=TA_LEFT,
    )
    kpi_label_style = ParagraphStyle(
        "kpi_label",
        parent=body_style,
        fontSize=7.5,
        leading=9,
        textColor=MUTED,
        alignment=TA_LEFT,
    )
    kpi_value_style = ParagraphStyle(
        "kpi_value",
        parent=body_style,
        fontSize=15,
        leading=18,
        fontName="Helvetica-Bold",
        textColor=TEXT,
        alignment=TA_LEFT,
    )
    bullet_style = ParagraphStyle(
        "bullet",
        parent=body_style,
        leftIndent=10,
        firstLineIndent=0,
        leading=13,
        spaceAfter=5,
    )
    chart_title_style = ParagraphStyle(
        "chart_title",
        parent=styles["Heading3"],
        fontSize=11,
        leading=14,
        fontName="Helvetica-Bold",
        textColor=TEXT,
        spaceBefore=6,
        spaceAfter=3,
    )
    caption_style = ParagraphStyle(
        "caption",
        parent=body_style,
        fontSize=8.5,
        leading=11,
        textColor=MUTED,
        spaceAfter=6,
    )

    metric_rows = [
        ("Total Sales", _format_currency(float(kpis["total_sales"])), SOFT_BLUE),
        ("Total Profit", _format_currency(float(kpis["total_profit"])), SOFT_GREEN),
        ("Total Orders", f"{int(kpis['total_orders']):,}", SOFT_BLUE),
        ("Average Discount", f"{float(kpis['avg_discount']) * 100:.1f}%", SOFT_AMBER),
        ("Profit Margin", f"{float(kpis['profit_margin_pct']):.2f}%", SOFT_GREEN),
        ("Negative Profit Rows", f"{int(kpis['negative_profit_rows']):,}", SOFT_RED),
    ]

    metric_cells = []
    for label, value, _ in metric_rows:
        metric_cells.append(
            [
                Paragraph(str(label), kpi_label_style),
                Spacer(1, 2),
                Paragraph(str(value), kpi_value_style),
            ]
        )

    kpi_table = Table(
        [metric_cells[:2], metric_cells[2:4], metric_cells[4:6]],
        colWidths=[doc.width / 2.0, doc.width / 2.0],
        hAlign="LEFT",
    )
    kpi_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), metric_rows[0][2]),
                ("BACKGROUND", (1, 0), (1, 0), metric_rows[1][2]),
                ("BACKGROUND", (0, 1), (0, 1), metric_rows[2][2]),
                ("BACKGROUND", (1, 1), (1, 1), metric_rows[3][2]),
                ("BACKGROUND", (0, 2), (0, 2), metric_rows[4][2]),
                ("BACKGROUND", (1, 2), (1, 2), metric_rows[5][2]),
                ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, BORDER),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]
        )
    )

    summary_text = (
        f"This report reviews <b>{int(kpis['total_rows']):,}</b> Superstore transactions from <b>{kpis['start_date']}</b> "
        f"to <b>{kpis['end_date']}</b>. The objective is to highlight where revenue is concentrated, where margin is leaking, "
        f"and which actions would make the sales mix healthier."
    )
    summary_box = Table([[Paragraph(summary_text, body_style)]], colWidths=[doc.width])
    summary_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), SOFT_BLUE),
                ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )

    insight_items = [Paragraph(f"- {str(insight)}", bullet_style) for insight in insights]

    recommendation_items = [
        Paragraph(f"- {str(item)}", bullet_style)
        for item in (recommendations or [])
    ]

    story = [
        Paragraph("Sales Performance Analysis Report", title_style),
        Paragraph("Superstore Dataset | Portfolio Project", subtitle_style),
        HRFlowable(width="100%", thickness=1, color=ACCENT, spaceAfter=12),
        summary_box,
        Spacer(1, 0.4 * cm),
        Paragraph("Executive KPI Snapshot", section_style),
        kpi_table,
        Spacer(1, 0.25 * cm),
        Paragraph("Key Findings", section_style),
        *insight_items,
    ]

    if recommendation_items:
        story.extend(
            [
                Spacer(1, 0.15 * cm),
                Paragraph("Recommended Actions", section_style),
                *recommendation_items,
            ]
        )

    story.extend(
        [
            PageBreak(),
            Paragraph("Chart Pack", section_style),
            Paragraph(
                "The following charts translate the analysis into a compact visual narrative for client review.",
                body_style,
            ),
            Spacer(1, 0.2 * cm),
        ]
    )

    chart_paths = list(chart_paths)
    for index, chart_path in enumerate(chart_paths):
        chart_title, chart_note = CHART_NOTES[index] if index < len(CHART_NOTES) else (f"Chart {index + 1}", "")
        story.append(Paragraph(chart_title, chart_title_style))
        story.append(Paragraph(chart_note, caption_style))
        story.append(_scaled_image(chart_path, doc.width, 8.5 * cm))
        story.append(Spacer(1, 0.35 * cm))

        if index < len(chart_paths) - 1 and (index + 1) % 2 == 0:
            story.append(PageBreak())

    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return target
