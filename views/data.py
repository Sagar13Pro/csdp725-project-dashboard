import plotly.express as px
import streamlit as st
from common import NAVY, TEAL, by_year, kpis, load, show, years
from findings import DATASETS

yr = years()
tide = by_year(load("tide_daily"), yr)
wx = by_year(load("weather_daily"), yr)
storms = by_year(load("storm_records"), yr)

st.title("Data at a glance")
st.caption("Three NOAA datasets for Ocean City, Maryland: tide, weather and storm records")
kpis([("Tide years (2002–26)", "25"), ("Tide readings", f"{tide['readings'].sum():,}"),
      ("Weather years (2008–25)", "18"), ("Weather days", f"{len(wx):,}"), ("Storm records", f"{len(storms):,}")])

c1, c2, c3 = st.columns(3)
with c1:
    show(px.bar(tide.groupby("year")["readings"].sum().reset_index(), x="year", y="readings",
                title="Tide readings per year", color_discrete_sequence=[TEAL]),
         "Six-minute tide readings in each year. A full year has about 87,600 readings, "
         "so a shorter bar means a part year or missing data.")
with c2:
    show(px.bar(wx.groupby("year").size().rename("days").reset_index(), x="year", y="days",
                title="Days with weather data per year", color_discrete_sequence=[NAVY]),
         "Days in each year with at least one weather reading. Weather data runs from July 2008 to December 2025.")
with c3:
    per_type = storms.groupby(["year", "type"]).size().rename("records").reset_index()
    show(px.bar(per_type, x="year", y="records", color="type", title="Storm records per year",
                color_discrete_sequence=px.colors.qualitative.Safe, labels={"type": "Storm type", "year": ""}),
         "NOAA storm records for Worcester County and the Maryland Beaches, by storm type. "
         "Most records are thunderstorm wind.")

st.dataframe(DATASETS, hide_index=True, use_container_width=True)
