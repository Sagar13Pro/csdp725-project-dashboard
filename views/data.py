import plotly.express as px
import streamlit as st
from common import NAVY, TEAL, by_year, kpis, load, show, years
from findings import DATASETS

yr = years()
tide = by_year(load("tide_daily"), yr)
wx = by_year(load("weather_daily"), yr)

st.title("Data at a glance")
st.caption("Six-minute NOAA readings for Ocean City, Maryland")
kpis([("Tide years (2002–26)", "25"), ("Tide readings", f"{tide['readings'].sum():,}"),
      ("Weather years (2008–25)", "18"), ("Weather days", f"{len(wx):,}"), ("Storm records", len(load("storm_records")))])

c1, c2 = st.columns(2)
with c1:
    show(px.bar(tide.groupby("year")["readings"].sum().reset_index(), x="year", y="readings",
                title="Tide readings per year", color_discrete_sequence=[TEAL]),
         "The number of six-minute tide readings in each year. A full year has about 87,600 readings, "
         "so a shorter bar means a part year or missing data.")
with c2:
    show(px.bar(wx.groupby("year").size().rename("days").reset_index(), x="year", y="days",
                title="Days with weather data per year", color_discrete_sequence=[NAVY]),
         "The number of days in each year with at least one weather reading. "
         "Weather data runs from July 2008 to December 2025.")
st.dataframe(DATASETS, hide_index=True, use_container_width=True)
