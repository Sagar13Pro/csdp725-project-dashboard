import plotly.express as px
import streamlit as st
from plotly.subplots import make_subplots
from common import COMPASS, HIGH, LOW, MONTHS, SEASON_COLORS, SEASONS, TEAL, by_year, gallery, kpis, load, section, show, years
from findings import FIGURES

yr = years()

st.title("Objective 3 · Extreme water level events (Sagar Patel)")

section("Extreme event explorer", "Interactive: changes with the year slider, event type and season. "
        "High = top 1% of readings (≥ 1.102 m), low = bottom 1% (≤ −0.154 m).")
kind = st.radio("Event type", ["High", "Low"], horizontal=True).lower()
seasons = st.multiselect("Season", SEASONS, default=SEASONS)
all_events = load(f"events_{kind}")
ev = by_year(all_events, yr)
ev = ev[ev["season"].isin(seasons)]
with_wx = ev[ev["weather_coverage_pct"] >= 25]

color = HIGH if kind == "high" else LOW
toward = ["N", "NE", "E"] if kind == "high" else ["NW", "W", "SW"]
pressure = "min_pressure_hpa" if kind == "high" else "max_pressure_hpa"
peak = ev["peak_level_m"].max() if kind == "high" else ev["peak_level_m"].min()
kpis([("Events", len(ev)), ("Most extreme level (m)", f"{peak:.3f}" if len(ev) else "–"),
      ("Median hours past line", f"{ev['hours_beyond_threshold'].median():.1f}" if len(ev) else "–"),
      ("Events with weather data", len(with_wx)),
      (f"Wind from {'/'.join(toward)}", f"{with_wx['wind_from'].isin(toward).mean():.0%}" if len(with_wx) else "–")])

c1, c2 = st.columns([3, 2])
with c1:
    show(px.scatter(ev, x="peak_time_utc", y="peak_level_m", color="season", size="hours_beyond_threshold",
                    hover_data=["rank", "peak_time_local", "storm"], category_orders={"season": SEASONS},
                    color_discrete_map=SEASON_COLORS, title="Events over time (size = hours past the line)",
                    labels={"peak_time_utc": "", "peak_level_m": "m"}),
         "Each dot is one event at its peak date and level. Colour shows the season and dot size shows how many "
         "hours the water stayed past the threshold. Hover over a dot to see the storm name.")
with c2:
    per_year = ev.groupby("year").size().reindex(range(yr[0], yr[1] + 1), fill_value=0)
    show(px.bar(x=per_year.index, y=per_year.values, title="Events per year", color_discrete_sequence=[color],
                labels={"x": "Year", "y": "Events"}),
         "The number of events in each year, to check whether they are becoming more frequent. "
         "Sea level rise alone makes high events more common and low events less common over time.")
c1, c2, c3 = st.columns(3)
with c1:
    by_month = ev["month"].value_counts().reindex(range(1, 13), fill_value=0)
    show(px.bar(x=MONTHS, y=by_month.values, title="Events by month", color_discrete_sequence=[color],
                labels={"x": "", "y": "Events"}),
         "The number of events in each month, to show the time of year when they happen most.", 340)
with c2:
    wind = with_wx["wind_from"].value_counts().reindex(COMPASS, fill_value=0)
    show(px.bar_polar(r=wind.values, theta=COMPASS, title="Wind direction before the peak (from)",
                      color_discrete_sequence=[color]),
         "The direction the wind came from in the 12 hours before each peak. Winds from the sea (N, NE, E) push "
         "water onto the coast and winds from land (NW, W, SW) push it away.", 340)
with c3:
    show(px.scatter(with_wx, x=pressure, y="peak_level_m", hover_data=["rank", "storm"], color_discrete_sequence=[color],
                    title=f"Peak level vs {'lowest' if kind == 'high' else 'highest'} pressure",
                    labels={pressure: "hPa", "peak_level_m": "m"}),
         "Each dot is an event with weather data, to check whether more extreme water levels come with more "
         "extreme air pressure. Storms bring low pressure.", 340)

st.subheader("Top 10 events")
columns = {"rank": "Rank", "peak_time_local": "Peak (local time)", "peak_level_m": "Level (m)",
           "hours_beyond_threshold": "Hours past line", "tide_cycles": "Tides", "max_wind_ms": "Max wind (m/s)",
           pressure: "Pressure (hPa)", "wind_from": "Wind from", "storm": "Storm"}
st.dataframe(ev.nsmallest(10, "rank")[list(columns)].rename(columns=columns), hide_index=True, use_container_width=True)

st.subheader("Event close-up")
top10 = all_events.head(10)
rank = st.selectbox("Choose an event", top10["rank"], format_func=dict(zip(top10["rank"], top10["label"])).get)
windows = load("event_windows")
w = windows[(windows["kind"] == kind) & (windows["rank"] == rank)]
fig = make_subplots(rows=3, cols=1, shared_xaxes=True, vertical_spacing=0.05,
                    subplot_titles=["Water level (m)", "Air pressure (hPa)", "Wind (m/s)"])
fig.add_scatter(x=w["datetime_utc"], y=w["water_level_m"], name="Water level", line=dict(color=TEAL), row=1, col=1)
fig.add_hline(y=1.102 if kind == "high" else -0.154, line_dash="dash", line_color=color, row=1, col=1)
fig.add_scatter(x=w["datetime_utc"], y=w["pressure_hpa"], name="Pressure", line=dict(color="purple"), row=2, col=1)
fig.add_scatter(x=w["datetime_utc"], y=w["gust_ms"], name="Gust", line=dict(color="#9BD39B"), row=3, col=1)
fig.add_scatter(x=w["datetime_utc"], y=w["wind_speed_ms"], name="Wind speed", line=dict(color="green"), row=3, col=1)
show(fig, "Water level, air pressure and wind for three days either side of the chosen event. "
     "The dashed line is the event threshold. This shows how the storm built up and how long the water stayed high or low.",
     620)

section("Results from Objective 3: wind and pressure", "From the Objective 3 notebook (full 2002–2026 record).", static=True)
gallery(FIGURES["Sagar Patel"], cols=1)
