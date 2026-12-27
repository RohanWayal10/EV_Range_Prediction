from __future__ import annotations

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="EV Range Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -------------------- Theme --------------------
st.markdown("""
<style>
/* Trip Breakdown – Improve text visibility */
[data-testid="stMetric"] {
    background-color: #14283d !important;
    border: 1px solid #34516d !important;
    padding: 20px !important;
    border-radius: 16px !important;
}

[data-testid="stMetricLabel"] p {
    color: #dce9f7 !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 36px !important;
    font-weight: 700 !important;
}

[data-testid="stMetricDelta"] {
    color: #42e6a4 !important;
}
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Manrope', sans-serif; }
.stApp { background: radial-gradient(circle at 15% 0%, #183348 0, #0b1420 38%, #080e17 100%); color: #edf6ff; }
.block-container { max-width: 1450px; padding-top: 2rem; padding-bottom: 3rem; }
.hero { border: 1px solid #29465d; border-radius: 22px; padding: 26px 30px; background: linear-gradient(115deg,rgba(24,53,73,.96),rgba(12,25,39,.96)); margin-bottom: 22px; }
.eyebrow { color:#62dff2; letter-spacing:.18em; font-size:.72rem; font-weight:800; }
.hero h1 { font-size:2.25rem; margin:.35rem 0 .25rem 0; letter-spacing:-.04em; }
.sub { color:#9eb4c7; font-size:.95rem; }
.panel { background:rgba(17,31,46,.88); border:1px solid #294257; border-radius:18px; padding:20px 22px; }
.panel-title { color:#9eb6c9; font-size:.76rem; letter-spacing:.12em; font-weight:800; text-transform:uppercase; }
.metric { font-family:'DM Mono',monospace; font-size:2rem; color:#f2f9ff; margin-top:7px; }
.unit { color:#8da9bf; font-size:.95rem; }
.muted { color:#91a9bd; font-size:.82rem; }
.result { border:1px solid #2a6474; background:linear-gradient(135deg,rgba(19,67,78,.48),rgba(14,31,47,.95)); border-radius:20px; padding:23px; }
.result-number { font-family:'DM Mono',monospace; font-size:3rem; font-weight:500; color:#69e3f4; }
div[data-testid="stSlider"] label { color:#eaf5ff !important; font-weight:700; }
div[data-testid="stSlider"] [data-testid="stTickBar"] { background:#274459; }
div[data-testid="stMetric"] { background:#102235; border:1px solid #294257; padding:14px; border-radius:14px; }
hr { border-color:#294257; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="eyebrow">ELECTRIC VEHICLE INTELLIGENCE </div>
  <h1>RANGE <span style="color:#62dff2">/</span> ROUTE PREDICTOR</h1>
  <div class="sub">Adjust the two range controls. Results recalculate automatically — no Predict button.</div>
</div>
""", unsafe_allow_html=True)

# -------------------- Two primary adjustable range lines --------------------
left, right = st.columns(2, gap="large")
with left:
    st.markdown('<div class="panel-title">01 / Available vehicle range</div>', unsafe_allow_html=True)
    available_range = st.slider(
        "Vehicle range available (km)",
        min_value=20, max_value=700, value=320, step=5,
        help="Set the estimated driving range currently available in the vehicle."
    )
    st.markdown(f'<div class="metric">{available_range}<span class="unit"> km available</span></div>', unsafe_allow_html=True)
with right:
    st.markdown('<div class="panel-title">02 / Planned route distance</div>', unsafe_allow_html=True)
    route_distance = st.slider(
        "Planned route distance (km)",
        min_value=5, max_value=700, value=240, step=5,
        help="Set the total distance the vehicle needs to travel."
    )
    st.markdown(f'<div class="metric">{route_distance}<span class="unit"> km route</span></div>', unsafe_allow_html=True)

# -------------------- Automatic scenario estimate --------------------
# The two controls express a route-feasibility scenario. They do not feed the
# trained Ridge model; this is explicitly labelled as a deterministic simulator.
reserve_km = max(10.0, available_range * 0.10)
usable_range = max(0.0, available_range - reserve_km)
margin = available_range - route_distance
if route_distance <= usable_range:
    status = "ROUTE FEASIBLE"
    status_color = "#64e6b8"
    message = "The selected route fits within the available range while preserving the 10% reserve."
elif route_distance <= available_range:
    status = "TIGHT — LOW RESERVE"
    status_color = "#ffd27a"
    message = "The vehicle may reach the destination, but the 10% reserve would be used."
else:
    status = "CHARGING REQUIRED"
    status_color = "#ff8f8f"
    message = "The planned route exceeds the available range. A charging stop or shorter route is needed."

st.markdown("---")
st.markdown("### Live prediction")
a, b = st.columns([1.35, 1], gap="large")
with a:
    st.markdown(f"""
    <div class="result">
      <div class="eyebrow">AUTOMATIC ROUTE ASSESSMENT</div>
      <div style="font-size:1.25rem;font-weight:800;color:{status_color};margin-top:12px">{status}</div>
      <div class="result-number">{margin:+.0f}<span class="unit"> km</span></div>
      <div style="color:#d6e6f2;font-weight:700">Range remaining after planned route</div>
      <div class="muted" style="margin-top:9px">{message}</div>
    </div>
    """, unsafe_allow_html=True)
with b:
    st.markdown('<div class="panel-title">Trip breakdown</div>', unsafe_allow_html=True)
    st.metric("Available range", f"{available_range:,} km")
    st.metric("Planned route", f"{route_distance:,} km")
    st.metric("10% safety reserve", f"{reserve_km:.0f} km")
    st.metric("Range after route", f"{margin:+.0f} km")

# Visual comparison updates on every slider movement.
chart = pd.DataFrame({
    "Distance": ["Planned route", "Available range", "Usable range after reserve"],
    "Kilometres": [route_distance, available_range, usable_range],
}).set_index("Distance")
st.markdown("### Range comparison")
st.bar_chart(chart, horizontal=True, color="#39cde5")

st.markdown("---")
st.markdown("### About this demonstration")
st.info(
    "This interview interaction is a transparent route-feasibility simulator based on the two selected range values. "
    "It is not a prediction from the trained Ridge model. The research Ridge model predicts Wh/km from a 60-second "
    "VED telemetry feature window; arbitrary vehicle and road inputs cannot be passed to it without a separately "
    "validated feature-generation and model pipeline."
)
st.caption("EV RANGE INTELLIGENCE · INTERACTIVE SCENARIO DEMO")
