import plotly.express as px
import streamlit as st
from common import HIGH, MONTHS, NAVY, SEASONS, TEAL, by_year, gallery, kpis, load, section, show, years
from findings import FIGURES, OBJ4_KPIS, OBJ4_NOTES

yr = years()
tide = by_year(load("tide_daily"), yr)
wx = by_year(load("weather_daily"), yr)
has_wx = len(wx) > 0

st.title("Objective 4 · Tide and weather analysis and prediction (Devika Paranjpe)")

section("Tide and weather patterns for the selected years", "Interactive: changes with the year slider.")
kpis([("Avg water level (m)", f"{tide['wl_mean'].mean():.3f}"), ("Highest level (m)", f"{tide['wl_max'].max():.2f}"),
      ("Avg wind (m/s)", f"{wx['wind_mean'].mean():.2f}" if has_wx else "–"),
      ("Strongest gust (m/s)", f"{wx['gust_max'].max():.1f}" if has_wx else "–"),
      ("Lowest pressure (hPa)", f"{wx['pressure_min'].min():.1f}" if has_wx else "–")])
c1, c2 = st.columns(2)
with c1:
    level = tide.groupby("month")["wl_mean"].mean().reindex(range(1, 13))
    show(px.bar(x=MONTHS, y=level.values, title="Average water level by month (m)", color_discrete_sequence=[TEAL],
                labels={"x": "", "y": "m"}),
         "The average water level in each calendar month for the selected years, to show the yearly tide cycle.")
with c2:
    show(px.box(tide, x="season", y="wl_mean", category_orders={"season": SEASONS}, color_discrete_sequence=[TEAL],
                title="Daily average water level by season (m)", labels={"season": "", "wl_mean": "m"}),
         "The spread of daily average water levels in each season. The box holds the middle half of the days "
         "and the dots are unusual days.")
c1, c2, c3 = st.columns(3)
with c1:
    wind = wx.groupby("month")["wind_mean"].mean().reindex(range(1, 13))
    show(px.line(x=MONTHS, y=wind.values, markers=True, title="Average wind speed by month (m/s)",
                 color_discrete_sequence=[NAVY], labels={"x": "", "y": "m/s"}),
         "The average wind speed in each month, to show the windy and calm parts of the year.", 340)
with c2:
    temp = wx.groupby("month")[["air_temp", "water_temp"]].mean().reindex(range(1, 13))
    temp = temp.rename(columns={"air_temp": "Air", "water_temp": "Water"}).set_axis(MONTHS)
    show(px.line(temp, markers=True, title="Air and water temperature by month (°C)", color_discrete_sequence=[HIGH, TEAL],
                 labels={"index": "", "value": "°C", "variable": ""}),
         "The average air and sea water temperature in each month, to show the seasonal weather cycle.", 340)
with c3:
    pressure = wx.groupby("season")["pressure_mean"].mean().reindex(SEASONS)
    show(px.bar(x=SEASONS, y=pressure.values, title="Average air pressure by season (hPa)", color_discrete_sequence=[NAVY],
                range_y=[1010, 1022], labels={"x": "", "y": "hPa"}),
         "The average air pressure in each season. The axis starts at 1010 hPa so the small differences are visible.",
         340)

section("Results from Objective 4: analysis and prediction models", "From the tide, weather and merged-data notebooks. "
        "The models use merged tide and weather data for 2009–2014.", static=True)
kpis(OBJ4_KPIS)
st.markdown(OBJ4_NOTES)
t1, t2, t3 = st.tabs(["Tide analysis", "Weather analysis", "Prediction models"])
with t1:
    gallery(FIGURES["Devika tide"], cols=2)
with t2:
    gallery(FIGURES["Devika weather"], cols=3)
with t3:
    gallery(FIGURES["Devika models"], cols=2)
