import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from statsmodels.tsa.holtwinters import ExponentialSmoothing

st.set_page_config(layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("cleaned_superstore.csv")
    df["Order.Date"] = pd.to_datetime(df["Order.Date"])
    return df

df = load_data()

st.title("📈 Sales Forecast")

monthly = df.groupby(df["Order.Date"].dt.to_period("M"))["Sales"].sum()
monthly.index = monthly.index.to_timestamp()

model = ExponentialSmoothing(monthly, trend="add")
fit = model.fit()
forecast = fit.forecast(3)

fig = go.Figure()
fig.add_trace(go.Scatter(x=monthly.index, y=monthly/1_000_000, name="Actual"))
fig.add_trace(go.Scatter(x=forecast.index, y=forecast/1_000_000, name="Forecast", line=dict(dash="dash")))

fig.update_layout(title="3-Month Forecast (Millions)")

st.plotly_chart(fig, use_container_width=True)