import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from common import HIGH, LOW, TEAL, by_year, kpis, load, show, years
from findings import OBJECTIVES

yr = years()
tide = by_year(load("tide_daily"), yr)
high = by_year(load("events_high"), yr)
low = by_year(load("events_low"), yr)
yearly = tide.groupby("year")["wl_mean"].mean()
trend = np.poly1d(np.polyfit(yearly.index, yearly.values, 1)) if len(yearly) > 1 else None

st.title("Ocean City Tide and Weather Data Analysis")
st.caption("Trends, seasonal patterns and extreme water levels at Ocean City, Maryland (NOAA station 8570283)")
kpis([("Tide readings", f"{tide['readings'].sum():,}"), ("Years of data", len(yearly)),
      ("Extreme high events", len(high)), ("Extreme low events", len(low)),
      ("Sea level rise (mm/yr)", f"{trend.coef[0] * 1000:.1f}" if trend is not None else "–")])

fig = go.Figure()
fig.add_scatter(x=tide["datetime_utc"], y=tide["wl_max"], name="Daily highest", line=dict(color=TEAL, width=0.6))
fig.add_scatter(x=tide["datetime_utc"], y=tide["wl_min"], name="Daily lowest", line=dict(color="#9AA5AB", width=0.6))
fig.add_scatter(x=high["peak_time_utc"], y=high["peak_level_m"], mode="markers", name="High events",
                marker=dict(color=HIGH, size=6), text=high["storm"])
fig.add_scatter(x=low["peak_time_utc"], y=low["peak_level_m"], mode="markers", name="Low events",
                marker=dict(color=LOW, size=6), text=low["storm"])
fig.update_layout(title="Daily water level and extreme events (m above MLLW)")
show(fig, "The highest and lowest water level of each day, with every extreme high and low event marked. "
     "It shows when the big events happened across the whole record. Hover over a dot to see the storm name.", 420)

c1, c2 = st.columns(2)
with c1:
    fig = px.scatter(x=yearly.index, y=yearly.values, title="Yearly average water level with trend",
                     labels={"x": "Year", "y": "m"}, color_discrete_sequence=[TEAL])
    if trend is not None:
        fig.add_scatter(x=yearly.index, y=trend(yearly.index), mode="lines", name="Trend", line=dict(color=HIGH, dash="dash"))
    show(fig, "The average water level of each year with a straight trend line. "
         "The slope of the line is the sea level rise shown in the key numbers above.")
with c2:
    per_year = pd.DataFrame({"High": high["year"].value_counts(), "Low": low["year"].value_counts()}).fillna(0).sort_index()
    show(px.bar(per_year, barmode="group", title="Extreme events per year", color_discrete_sequence=[HIGH, LOW],
                labels={"value": "Events", "index": "Year", "variable": ""}),
         "The number of high and low events in each year, to see whether events are becoming more or less common. "
         "2002 and 2026 are part years.")

st.subheader("Objectives")
for col, (title, member, text) in zip(st.columns(4), OBJECTIVES):
    with col.container(border=True):
        st.markdown(f"**Objective {title}**  \n{member}")
        st.caption(text)
