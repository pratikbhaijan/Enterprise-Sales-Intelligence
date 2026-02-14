import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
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

st.title("🚀 Executive Sales Intelligence Engine")

# ---------------------------------------------------
# FILTERS
# ---------------------------------------------------
st.sidebar.title("🔎 Executive Filters")

region = st.sidebar.multiselect(
    "Region",
    sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

category = st.sidebar.multiselect(
    "Category",
    sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

df = df[(df["Region"].isin(region)) & (df["Category"].isin(category))]

if df.empty:
    st.error("No data available.")
    st.stop()

# ---------------------------------------------------
# KPI BASE VALUES
# ---------------------------------------------------
total_revenue = df["Sales"].sum()
total_profit = df["Profit"].sum()
margin = (total_profit / total_revenue) * 100

# ---------------------------------------------------
# DISCOUNT SIMULATION SECTION
# ---------------------------------------------------
st.markdown("## 🎛 Discount Optimization Simulator")

col1, col2 = st.columns(2)

with col1:
    adjustment = st.slider(
        "Reduce Discount by (%)",
        min_value=0,
        max_value=30,
        value=5
    )

with col2:
    elasticity = st.slider(
        "Demand Elasticity (Sales Sensitivity)",
        min_value=0.0,
        max_value=2.0,
        value=0.5,
        step=0.1
    )

# ---- SIMULATION LOGIC ----
simulated_profit = total_profit + (total_revenue * (adjustment / 100))
simulated_margin = (simulated_profit / total_revenue) * 100
simulated_sales = total_revenue * (1 - (adjustment / 100) * elasticity)

# ---------------------------------------------------
# KPI WITH DELTA INDICATORS
# ---------------------------------------------------
st.markdown("## 📊 KPI Impact Analysis")

k1, k2, k3 = st.columns(3)

k1.metric(
    "Revenue (M)",
    f"{total_revenue/1_000_000:.2f}",
    delta=f"{(simulated_sales-total_revenue)/1_000_000:.2f} M"
)

k2.metric(
    "Profit (M)",
    f"{total_profit/1_000_000:.2f}",
    delta=f"{(simulated_profit-total_profit)/1_000_000:.2f} M"
)

k3.metric(
    "Margin %",
    f"{margin:.2f}",
    delta=f"{simulated_margin-margin:.2f}%"
)

st.markdown("---")

# ---------------------------------------------------
# BEFORE VS AFTER COMPARISON CHART
# ---------------------------------------------------
st.markdown("## 📈 Before vs After Simulation")

comparison_df = pd.DataFrame({
    "Scenario": ["Before", "After"],
    "Sales": [total_revenue/1_000_000, simulated_sales/1_000_000],
    "Profit": [total_profit/1_000_000, simulated_profit/1_000_000]
})

fig_compare = px.bar(
    comparison_df,
    x="Scenario",
    y=["Sales", "Profit"],
    barmode="group",
    title="Sales & Profit Comparison (Millions)"
)

st.plotly_chart(fig_compare, use_container_width=True)

st.markdown("---")

# ---------------------------------------------------
# MONTE CARLO SIMULATION
# ---------------------------------------------------
st.markdown("## 🎲 Monte Carlo Pricing Simulation")

simulations = 500
random_adjustments = np.random.normal(loc=adjustment, scale=2, size=simulations)

mc_profits = []
for adj in random_adjustments:
    adj = max(0, adj)
    profit_sim = total_profit + (total_revenue * (adj / 100))
    mc_profits.append(profit_sim)

mc_df = pd.DataFrame({"Simulated Profit": mc_profits})

fig_mc = px.histogram(
    mc_df,
    x="Simulated Profit",
    nbins=30,
    title="Distribution of Simulated Profit Outcomes"
)

st.plotly_chart(fig_mc, use_container_width=True)

st.markdown(f"""
**Expected Profit (M):** {np.mean(mc_profits)/1_000_000:.2f}  
**Best Case (M):** {np.max(mc_profits)/1_000_000:.2f}  
**Worst Case (M):** {np.min(mc_profits)/1_000_000:.2f}
""")

st.markdown("---")

# ---------------------------------------------------
# FORECAST WITH INSIGHTS
# ---------------------------------------------------
st.markdown("## 🔮 Sales Forecast & Strategic Insight")

monthly = df.groupby(df["Order.Date"].dt.to_period("M"))["Sales"].sum()
monthly.index = monthly.index.to_timestamp()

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

growth_rate = ((forecast.mean() - monthly.mean()) / monthly.mean()) * 100

if growth_rate > 5:
    insight = "Strong growth momentum detected. Consider inventory scaling."
elif growth_rate > 0:
    insight = "Moderate growth expected. Maintain current strategic pricing."
else:
    insight = "Forecast indicates slowdown. Discount optimization critical."

st.markdown(f"""
### 📊 Forecast Insight

Projected average growth: {growth_rate:.2f}%  

Strategic Interpretation:  
{insight}
""")

st.markdown("---")
st.caption("Enterprise Simulation & Forecast Engine | Built by Pratik")