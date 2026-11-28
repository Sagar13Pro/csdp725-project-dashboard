import plotly.express as px
import streamlit as st
from common import HIGH, TEAL, by_year, gallery, kpis, load, section, show, years
from findings import FIGURES, OBJ2_DATASETS, OBJ2_GAPS, OBJ2_KPIS

yr = years()
q = by_year(load("tide_quality_monthly"), yr)
rows, missing = q["rows"].sum(), q["missing"].sum()

st.title("Objective 2 · Tide data cleaning (Teana Atia)")

section("Tide data quality over time", "Interactive: changes with the year slider. Built from the prepared six-minute timeline.")
kpis([("Expected readings", f"{rows:,}"), ("Missing water levels", f"{missing:,}"),
      ("Completeness", f"{100 * (1 - missing / rows):.2f}%" if rows else "–"),
      ("Readings with a NOAA flag", f"{q['flagged'].sum():,}"), ("Preliminary readings", f"{q['preliminary'].sum():,}")])
c1, c2 = st.columns(2)
with c1:
    show(px.bar(q, x="month", y="missing", title="Missing water levels per month", color_discrete_sequence=[HIGH],
                labels={"month": "", "missing": "Missing readings"}),
         "The number of six-minute readings with no water level in each month. "
         "Tall bars show the gaps that had to be checked during cleaning.")
with c2:
    show(px.line(q.assign(pct=q["flagged"] / q["rows"] * 100), x="month", y="pct", title="Readings with a NOAA quality flag (%)",
                 color_discrete_sequence=[TEAL], labels={"month": "", "pct": "%"}),
         "The share of readings in each month that NOAA marked as questionable or inferred. "
         "These readings were kept but should be used with care.")

section("Results from Objective 2: cleaning steps and gap checks",
        "From the cleaning report, handoff report and notebook.", static=True)
kpis(OBJ2_KPIS)
c1, c2 = st.columns(2)
c1.markdown("**Two delivered datasets**")
c1.dataframe(OBJ2_DATASETS, hide_index=True)
c2.markdown("**How gaps were handled (NOAA guidance)**")
c2.markdown(OBJ2_GAPS)
gallery(FIGURES["Teana Atia"], cols=2)
