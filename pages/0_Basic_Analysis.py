import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from statsmodels.tsa.holtwinters import ExponentialSmoothing

st.set_page_config(layout="wide")

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("cleaned_superstore.csv")
    df["Order.Date"] = pd.to_datetime(df["Order.Date"])
    return df

df = load_data()

st.title("📊 Basic Sales Performance Analysis")
st.markdown("### Foundational Business Overview")

# ---------------------------------------------------
# KPI SECTION
# ---------------------------------------------------
total_revenue = df["Sales"].sum()
total_profit = df["Profit"].sum()
margin = (total_profit / total_revenue) * 100
orders = df["Order.ID"].nunique()

k1, k2, k3, k4 = st.columns(4)

k1.metric("Total Revenue (M)", f"{total_revenue/1_000_000:.2f}")
k2.metric("Total Profit (M)", f"{total_profit/1_000_000:.2f}")
k3.metric("Profit Margin %", f"{margin:.2f}")
k4.metric("Total Orders", f"{orders:,}")

st.markdown("---")

# ---------------------------------------------------
# MONTHLY TREND
# ---------------------------------------------------
st.markdown("## 📈 Monthly Sales Trend")

monthly = df.groupby(df["Order.Date"].dt.to_period("M"))["Sales"].sum()
monthly.index = monthly.index.to_timestamp()

fig_trend = px.line(
    x=monthly.index,
    y=monthly/1_000_000,
    labels={"x": "Month", "y": "Sales (M)"},
    title="Monthly Sales Trend (Millions)"
)

st.plotly_chart(fig_trend, use_container_width=True)

st.markdown("---")

# ---------------------------------------------------
# REGION ANALYSIS
# ---------------------------------------------------
st.markdown("## 🌍 Region-wise Performance")

region_perf = df.groupby("Region").agg({
    "Sales": "sum",
    "Profit": "sum"
}).reset_index()

region_perf["Margin_%"] = (region_perf["Profit"] / region_perf["Sales"]) * 100
region_perf["Sales_M"] = region_perf["Sales"] / 1_000_000

fig_region = px.bar(
    region_perf.sort_values("Sales", ascending=False),
    x="Region",
    y="Sales_M",
    color="Margin_%",
    title="Revenue by Region (Millions)"
)

st.plotly_chart(fig_region, use_container_width=True)

st.markdown("---")

# ---------------------------------------------------
# CATEGORY PERFORMANCE
# ---------------------------------------------------
st.markdown("## 📦 Category Performance")

category_perf = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum"
}).reset_index()

category_perf["Margin_%"] = (category_perf["Profit"] / category_perf["Sales"]) * 100
category_perf["Sales_M"] = category_perf["Sales"] / 1_000_000

fig_category = px.bar(
    category_perf,
    x="Category",
    y="Sales_M",
    color="Margin_%",
    title="Category Revenue & Margin"
)

st.plotly_chart(fig_category, use_container_width=True)

st.markdown("---")

# ---------------------------------------------------
# TOP 5 CUSTOMERS
# ---------------------------------------------------
st.markdown("## 👥 Top 5 Customers by Revenue")

top_customers = (
    df.groupby("Customer.Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

top_df = top_customers.reset_index()
top_df["Sales_M"] = top_df["Sales"] / 1_000_000

fig_top = px.bar(
    top_df,
    x="Customer.Name",
    y="Sales_M",
    title="Top 5 Customers (Millions)"
)

st.plotly_chart(fig_top, use_container_width=True)

st.markdown("---")

# ---------------------------------------------------
# BASIC FORECAST
# ---------------------------------------------------
st.markdown("## 🔮 Basic 3-Month Forecast")

model = ExponentialSmoothing(monthly, trend="add")
fit = model.fit()
forecast = fit.forecast(3)

fig_forecast = go.Figure()

fig_forecast.add_trace(go.Scatter(
    x=monthly.index,
    y=monthly/1_000_000,
    name="Actual"
))

fig_forecast.add_trace(go.Scatter(
    x=forecast.index,
    y=forecast/1_000_000,
    name="Forecast",
    line=dict(dash="dash")
))

st.plotly_chart(fig_forecast, use_container_width=True)

st.markdown("---")
st.caption("Basic Foundational Analysis | Built by Pratik")