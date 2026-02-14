import streamlit as st
import pandas as pd
import numpy as np
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, PageBreak
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from statsmodels.tsa.holtwinters import ExponentialSmoothing
import tempfile
from datetime import datetime

st.title("📥 Executive Summary Report (Minimalist Edition)")

@st.cache_data
def load_data():
    df = pd.read_csv("cleaned_superstore.csv")
    df["Order.Date"] = pd.to_datetime(df["Order.Date"])
    return df

df = load_data()

# -------------------------
# CORE METRICS
# -------------------------
total_revenue = df["Sales"].sum()
total_profit = df["Profit"].sum()
margin = (total_profit / total_revenue) * 100

region_perf = df.groupby("Region").agg({
    "Sales": "sum",
    "Profit": "sum"
}).reset_index()
region_perf["Margin_%"] = (region_perf["Profit"] / region_perf["Sales"]) * 100

category_perf = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum"
}).reset_index()
category_perf["Margin_%"] = (category_perf["Profit"] / category_perf["Sales"]) * 100

monthly = df.groupby(df["Order.Date"].dt.to_period("M"))["Sales"].sum()
monthly.index = monthly.index.to_timestamp()

model = ExponentialSmoothing(monthly, trend="add")
fit = model.fit()
forecast = fit.forecast(3)
forecast_growth = ((forecast.mean() - monthly.mean()) / monthly.mean()) * 100

# -------------------------
# REPORT GENERATION
# -------------------------
if st.button("Generate Executive PDF"):

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")

    doc = SimpleDocTemplate(
        temp_file.name,
        rightMargin=50,
        leftMargin=50,
        topMargin=60,
        bottomMargin=40
    )

    elements = []

    # -------------------------
    # CUSTOM STYLES
    # -------------------------
    title_style = ParagraphStyle(
        name='TitleStyle',
        fontName='Helvetica-Bold',
        fontSize=22,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        name='HeadingStyle',
        fontName='Helvetica-Bold',
        fontSize=14,
        spaceAfter=8
    )

    body_style = ParagraphStyle(
        name='BodyStyle',
        fontName='Helvetica',
        fontSize=11,
        leading=16,
        spaceAfter=8
    )

    # -------------------------
    # COVER SECTION
    # -------------------------
    elements.append(Paragraph("Executive Sales Performance Summary", title_style))
    elements.append(Paragraph(f"Report Date: {datetime.today().strftime('%B %d, %Y')}", body_style))
    elements.append(Spacer(1, 0.4 * inch))

    # -------------------------
    # KEY METRICS
    # -------------------------
    elements.append(Paragraph("Key Financial Highlights", heading_style))

    metrics_data = [
        ["Metric", "Value"],
        ["Total Revenue", f"${total_revenue:,.0f}"],
        ["Total Profit", f"${total_profit:,.0f}"],
        ["Profit Margin", f"{margin:.2f}%"],
        ["Forecast Growth (Next 3 Months)", f"{forecast_growth:.2f}%"]
    ]

    table = Table(metrics_data, colWidths=[3.5*inch, 2*inch])

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#E5E7EB")),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 11),
        ('ALIGN', (1,1), (-1,-1), 'RIGHT'),
        ('GRID', (0,0), (-1,-1), 0.3, colors.grey),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6)
    ]))

    elements.append(table)
    elements.append(Spacer(1, 0.4 * inch))

    # -------------------------
    # EXECUTIVE NARRATIVE
    # -------------------------
    elements.append(Paragraph("Executive Interpretation", heading_style))

    narrative = f"""
Overall revenue stands at ${total_revenue:,.0f} with a profitability margin of {margin:.2f}%.
Forecasting models indicate an expected growth rate of {forecast_growth:.2f}% over the next quarter.

Regional margin dispersion suggests uneven pricing efficiency,
while category-level profitability indicates potential optimization
opportunities in lower-performing segments.

Strategic focus should prioritize margin stabilization,
controlled discount governance, and alignment with forecasted demand.
"""
    elements.append(Paragraph(narrative, body_style))
    elements.append(PageBreak())

    # -------------------------
    # REGIONAL TABLE
    # -------------------------
    elements.append(Paragraph("Regional Performance Overview", heading_style))
    elements.append(Spacer(1, 0.2 * inch))

    region_table_data = [["Region", "Revenue", "Margin %"]]

    for _, row in region_perf.iterrows():
        region_table_data.append([
            row["Region"],
            f"${row['Sales']:,.0f}",
            f"{row['Margin_%']:.2f}%"
        ])

    region_table = Table(region_table_data, colWidths=[2.5*inch, 2*inch, 1*inch])

    region_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#E5E7EB")),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('ALIGN', (1,1), (-1,-1), 'RIGHT'),
        ('GRID', (0,0), (-1,-1), 0.3, colors.grey),
    ]))

    elements.append(region_table)
    elements.append(PageBreak())

    # -------------------------
    # CATEGORY TABLE
    # -------------------------
    elements.append(Paragraph("Category Performance Summary", heading_style))
    elements.append(Spacer(1, 0.2 * inch))

    category_table_data = [["Category", "Revenue", "Margin %"]]

    for _, row in category_perf.iterrows():
        category_table_data.append([
            row["Category"],
            f"${row['Sales']:,.0f}",
            f"{row['Margin_%']:.2f}%"
        ])

    category_table = Table(category_table_data, colWidths=[2.5*inch, 2*inch, 1*inch])

    category_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#E5E7EB")),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('ALIGN', (1,1), (-1,-1), 'RIGHT'),
        ('GRID', (0,0), (-1,-1), 0.3, colors.grey),
    ]))

    elements.append(category_table)

    doc.build(elements)

    with open(temp_file.name, "rb") as f:
        st.download_button(
            "Download Executive Summary PDF",
            f,
            file_name="Executive_Sales_Summary_Minimalist.pdf"
        )