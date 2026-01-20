# app.py — Run with `streamlit run app.py`

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("synthetic_ev_data.csv")

st.title("EV Battery Health Dashboard 🚗🔋")

# Vehicle selector
vehicle = st.selectbox("Select Vehicle ID", df['vehicle_id'].unique())
vehicle_df = df[df['vehicle_id'] == vehicle]

# Metrics
latest = vehicle_df.iloc[-1]
st.metric(label="Latest Battery SoH (%)", value=f"{latest['battery_soh']:.2f}")
st.metric(label="Battery Temperature (°C)", value=f"{latest['battery_temp_C']:.2f}")
st.metric(label="State of Charge (%)", value=f"{latest['soc_percent']:.2f}")

# Line charts
st.subheader("Battery Temperature & SOC Over Time")
fig, ax = plt.subplots(figsize=(10, 4))
vehicle_df[['battery_temp_C', 'soc_percent']].plot(ax=ax)
st.pyplot(fig)

# Upload model prediction (optional)
st.subheader("Raw Data Snapshot")
st.dataframe(vehicle_df.tail(10))
