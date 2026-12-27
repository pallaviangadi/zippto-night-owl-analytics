
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent

@st.cache_data
def load_data():
    orders = pd.read_csv(ROOT_DIR / "orders.csv.gz")
    experiment = pd.read_csv(BASE_DIR / "experiment.csv")
    orders["order_date"] = pd.to_datetime(orders["order_date"])
    return orders, experiment

orders, experiment = load_data()

st.sidebar.title("Dashboard Filters")

cities = ["All"] + sorted(orders["city_clean"].dropna().unique())
selected_city = st.sidebar.selectbox("Select City", cities)

periods = ["All", "Day", "Night"]
selected_period = st.sidebar.selectbox("Select Period", periods)

filtered = orders.copy()

if selected_city != "All":
    filtered = filtered[filtered["city_clean"] == selected_city]

if selected_period != "All":
    filtered = filtered[filtered["time_period"] == selected_period]

st.title("🌙 Zippto Night Owl Analytics")
st.subheader("Late-night demand, delivery performance and profitability")

total_orders = len(filtered)
total_gmv = filtered["gmv"].sum()
aov = total_gmv / total_orders if total_orders else 0
on_time = filtered["is_on_time"].mean() * 100 if total_orders else 0

number_of_nights = 56
store_count = 16 if selected_city == "All" else 4

if selected_period == "Day":
    fixed_cost = 0
else:
    fixed_cost = number_of_nights * store_count * 2300

variable_contribution = filtered["variable_contribution"].sum()
total_contribution = variable_contribution - fixed_cost
margin_per_order = total_contribution / total_orders if total_orders else 0

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Orders", f"{total_orders:,}")
c2.metric("GMV", f"₹{total_gmv:,.0f}")
c3.metric("Average Order Value", f"₹{aov:,.2f}")
c4.metric("On-Time Delivery", f"{on_time:.2f}%")

c5, c6, c7 = st.columns(3)

c5.metric("Variable Contribution", f"₹{variable_contribution:,.0f}")
c6.metric("Night Store Cost", f"₹{fixed_cost:,.0f}")
c7.metric("Contribution / Order", f"₹{margin_per_order:,.2f}")

st.divider()

st.subheader("City-wise Orders")

city_data = filtered.groupby("city_clean").size().reset_index(name="orders")

fig1 = px.bar(
    city_data,
    x="city_clean",
    y="orders",
    color="city_clean",
    title="Orders by City"
)

st.plotly_chart(fig1, use_container_width=True)

st.subheader("Day vs Night Orders")

period_data = filtered.groupby("time_period").size().reset_index(name="orders")

fig2 = px.bar(
    period_data,
    x="time_period",
    y="orders",
    color="time_period"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Hourly Order Trends")

hourly = filtered.groupby("hour").size().reset_index(name="orders")

fig3 = px.line(hourly, x="hour", y="orders", markers=True)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

st.subheader("Free Delivery Experiment")

summary = experiment.groupby("experiment_group").agg(
    assigned_users=("customer_id", "count"),
    night_orders=("night_orders", "sum")
).reset_index()

summary["orders_per_user"] = (
    summary["night_orders"] / summary["assigned_users"]
)

st.dataframe(summary, use_container_width=True, hide_index=True)

st.subheader("Order Data Explorer")
st.dataframe(filtered.head(500), use_container_width=True, hide_index=True)
