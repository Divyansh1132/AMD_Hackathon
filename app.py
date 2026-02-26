import streamlit as st
from datetime import datetime
from streamlit_autorefresh import st_autorefresh
import pandas as pd

from data_utils import (
    get_live_footfall,
    get_shuttle_on_time_rate,
    get_bins_risk,
    get_campus_occupancy,
    get_water_saved_today,
    get_assets_attention,
)
from chart import (
    mobility_pulse_line,
    mobility_pulse_bars,
    mobility_map,
    sustainability_gauges,
    waste_pie_chart,
    water_line,
    occupancy_bar,
    maintenance_table_html,
)
from chatboat import ask as chatbot_ask

# page config
st.set_page_config(
    page_title="Campus as Micro-City Live Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
)

# auto refresh every 15 seconds
st_autorefresh(interval=15000, key="refresh")

# header
cols = st.columns([6, 2, 1])
cols[0].title("Campus as Micro-City Live Dashboard")
cols[1].markdown(f"**Last updated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}" )
if cols[2].button("Refresh"):
    st.experimental_rerun()

st.markdown("---")

# KPI cards

footfall, change = get_live_footfall()
shuttle = get_shuttle_on_time_rate()
brisk, btotal = get_bins_risk()
occupancy = get_campus_occupancy()
water = get_water_saved_today()
assets = get_assets_attention()

row1 = st.columns(3)
row2 = st.columns(3)

row1[0].metric("Live Footfall", f"{footfall:,} people", f"{change:+.0%} vs yesterday")
row1[1].metric("Shuttle On-Time Rate", f"{shuttle:.0%}")
row1[2].metric("Waste Bins at Risk", f"{risk}/{btotal} ({risk/btotal:.0%})")

row2[0].metric("Campus Occupancy", f"{occupancy:.0%}")
row2[1].metric("Water Saved Today", f"{water:,} L")
row2[2].metric("Assets Needing Attention", f"{assets} critical")

st.markdown("---")

# main insights sections
st.header("Mobility Pulse")
st.plotly_chart(mobility_pulse_line(), use_container_width=True)
st.plotly_chart(mobility_pulse_bars(), use_container_width=True)

# map display
m = mobility_map()
st.components.v1.html(m._repr_html_(), height=350)

st.markdown("---")
st.header("Sustainability Watch")
cols = st.columns(3)
for idx, fig in enumerate(sustainability_gauges()):
    cols[idx].plotly_chart(fig, use_container_width=True)
st.plotly_chart(waste_pie_chart(), use_container_width=True)
st.plotly_chart(water_line(), use_container_width=True)

st.markdown("---")
st.header("Space + Maintenance")
st.plotly_chart(occupancy_bar(), use_container_width=True)
st.write(maintenance_table_html(), unsafe_allow_html=True)

# sidebar chatbot
st.sidebar.header("Campus Advisor")
if "history" not in st.session_state:
    st.session_state.history = []

query = st.sidebar.text_input("Ask me something about campus data:")
if query:
    response = chatbot_ask(query)
    st.session_state.history.append((query, response))

for q, r in st.session_state.history:
    st.sidebar.markdown(f"**You:** {q}")
    st.sidebar.markdown(f"**Bot:** {r}")
