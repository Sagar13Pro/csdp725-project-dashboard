import plotly.express as px
import streamlit as st
from common import NAVY, by_year, gallery, kpis, load, section, show, years
from findings import FIGURES, OBJ1_CONCLUSION, OBJ1_DAY, OBJ1_WINDOW

yr = years()
storms = load("storm_records")
types = sorted(storms["type"].unique())

st.title("Objective 1 · Data collection and storm forecasting (Jungho An)")

section("Storm records explorer", "Interactive: changes with the year slider and the storm type filter. "
        "NOAA NCEI Storm Events for Worcester County and Maryland Beaches, 2008–2025.")
pick = st.multiselect("Storm type", types, default=types)
s = by_year(storms, yr)
s = s[s["type"].isin(pick)]
kpis([("Storm records", len(s)), ("Storm types", s["type"].nunique()),
      ("Property damage ($M)", f"{s['damage_usd'].sum() / 1e6:.2f}"), ("Years with records", s["year"].nunique())])
c1, c2 = st.columns([3, 2])
with c1:
    show(px.histogram(s, x="year", color="type", title="Storm records per year", labels={"year": "Year", "type": ""}),
         "The number of storms NOAA recorded in each year, coloured by storm type.")
with c2:
    show(px.bar(load("weather_missing"), x="missing_pct", y="variable", orientation="h", title="Weather readings missing (%)",
                color_discrete_sequence=[NAVY], labels={"missing_pct": "%", "variable": ""}),
         "The share of six-minute weather readings that are missing for each variable, after the missing-value "
         "codes are removed. It covers the full 2008–2025 record and does not change with the filters.")

section("Results from Objective 1: storm forecast models",
        "From the storm prediction report (random forest, trained to 2022, tested on 2023–2025).", static=True)
c1, c2 = st.columns(2)
c1.markdown("**Experiment 1 · forecast a specific day**")
c1.dataframe(OBJ1_DAY, hide_index=True)
c2.markdown("**Experiment 2 · forecast a storm window**")
c2.dataframe(OBJ1_WINDOW, hide_index=True)
gallery(FIGURES["Jungho An"], cols=4)
st.info(OBJ1_CONCLUSION)
