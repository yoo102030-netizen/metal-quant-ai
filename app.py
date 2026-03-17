
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Metal Quant AI", layout="wide")

st.title("Metal Quant AI Dashboard")

@st.cache_data
def load_data():
    return pd.read_csv("zinc_sample_data.csv", parse_dates=["date"])

df = load_data()

latest = df.iloc[-1]

col1, col2, col3 = st.columns(3)
col1.metric("Zinc Price (USD)", round(latest["zinc_price"],2))
col2.metric("LME Inventory", int(latest["lme_inventory"]))
col3.metric("China PMI", round(latest["china_pmi"],2))

st.subheader("Zinc Price Trend")
st.line_chart(df.set_index("date")["zinc_price"])

st.subheader("LME Inventory")
st.line_chart(df.set_index("date")["lme_inventory"])

st.subheader("Dollar Index (DXY)")
st.line_chart(df.set_index("date")["dxy"])

# Simple AI-style signal
price_trend = df["zinc_price"].iloc[-10:].mean() - df["zinc_price"].iloc[-30:-10].mean()
inventory_trend = df["lme_inventory"].iloc[-10:].mean() - df["lme_inventory"].iloc[-30:-10].mean()

signal = "HOLD"
if price_trend > 0 and inventory_trend < 0:
    signal = "BUY"
elif price_trend < 0 and inventory_trend > 0:
    signal = "SELL"

st.subheader("AI Signal")
st.success(signal)
