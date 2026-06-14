import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Smart Waste Dashboard", layout="wide")

st.title("Smart Waste Management Dashboard")

# Load data
df = pd.read_csv("data/multi_bin_log.csv")

selected_bin = st.selectbox("Select Bin ID", sorted(df["BinID"].unique()))
df = df[df["BinID"] == selected_bin]

# Convert status/alert codes
status_map = {0: "EMPTY", 1: "MEDIUM", 2: "FULL"}
alert_map = {0: "NORMAL", 1: "WARNING", 2: "CRITICAL"}

df["Status Label"] = df["Status"].map(status_map)
df["Alert Label"] = df["Alert"].map(alert_map)

# ---------------- KPI SECTION ----------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))
col2.metric("Avg Fill %", round(df["Fill%"].mean(), 2))
col3.metric("Max Fill %", round(df["Fill%"].max(), 2))

st.divider()

# ---------------- CHART 1 ----------------
st.subheader("Fill Level Trend")

fig1 = px.line(df, y="Fill%", title="Bin Fill Over Time")
st.plotly_chart(fig1, use_container_width=True)

# ---------------- CHART 2 ----------------
st.subheader("Status Distribution")

fig2 = px.histogram(df, x="Status Label", color="Status Label")
st.plotly_chart(fig2, use_container_width=True)

# ---------------- CHART 3 ----------------
st.subheader("Alert Distribution")

fig3 = px.histogram(df, x="Alert Label", color="Alert Label")
st.plotly_chart(fig3, use_container_width=True)

st.success("System running successfully")