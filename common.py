import base64
from html import escape
from pathlib import Path
import pandas as pd
import streamlit as st
from findings import STORMS

DATA = Path(__file__).parent / "data"
HIGH, LOW, TEAL, NAVY = "#B22222", "#E07B00", "#16697A", "#0B2A3C"
SEASONS = ["Winter", "Spring", "Summer", "Fall"]
SEASON_COLORS = {"Winter": "#2E6F9E", "Spring": "#4C9F70", "Summer": "#E0A100", "Fall": "#B5523B"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
COMPASS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
SEASON = {12: "Winter", 1: "Winter", 2: "Winter", 3: "Spring", 4: "Spring", 5: "Spring",
          6: "Summer", 7: "Summer", 8: "Summer", 9: "Fall", 10: "Fall", 11: "Fall"}
# Valid ranges; values outside (missing-value codes 99, 999, 9999) become empty
WEATHER_LIMITS = {"wind_dir_degT": (0, 360), "wind_speed_ms": (0, 90), "gust_ms": (0, 90),
                  "pressure_hpa": (850, 1100), "air_temp_c": (-40, 50), "water_temp_c": (-5, 40)}
WEATHER_NAMES = {"wind_dir_degT": "Wind direction", "wind_speed_ms": "Wind speed", "gust_ms": "Gust",
                 "pressure_hpa": "Air pressure", "air_temp_c": "Air temperature", "water_temp_c": "Water temperature"}


def read_series(path, cols):
    df = pd.read_csv(path, usecols=cols)
    df["datetime_utc"] = pd.to_datetime(df["datetime_utc"], utc=True, errors="coerce")
    return df.dropna(subset=["datetime_utc"]).drop_duplicates("datetime_utc").set_index("datetime_utc").sort_index()


def with_dates(df):
    df = df.assign(year=df.index.year, month=df.index.month)
    df["season"] = df["month"].map(SEASON)
    return df.round(3).reset_index()


@st.cache_resource(show_spinner="Loading tide data (first time only)...")
def tide():
    df = read_series(DATA / "Teana Atia/NOAA_OceanCity_Tide_Prepared_2002_2026.csv",
                     lambda c: c in ("datetime_utc", "water_level_m", "quality") or c.startswith("flag_"))
    flags = [c for c in df if c.startswith("flag_")]
    return pd.DataFrame({"water_level_m": df["water_level_m"], "flagged": (df[flags] == 1).any(axis=1),
                         "preliminary": df["quality"].eq("Preliminary")})


@st.cache_resource(show_spinner="Loading weather data (first time only)...")
def weather():
    wx = read_series(DATA / "Jungho An/weather_oceancity.csv", ["datetime_utc", *WEATHER_LIMITS])
    for col, (lo, hi) in WEATHER_LIMITS.items():
        wx[col] = pd.to_numeric(wx[col], errors="coerce").where(lambda s: s.between(lo, hi))
    return wx


def tide_daily():
    daily = tide()["water_level_m"].resample("D").agg(["max", "min", "mean", "count"])
    daily.columns = ["wl_max", "wl_min", "wl_mean", "readings"]
    return with_dates(daily[daily["readings"] > 0])


def tide_quality_monthly():
    t = tide()
    q = pd.DataFrame({"rows": 1, "missing": t["water_level_m"].isna(), "flagged": t["flagged"],
                      "preliminary": t["preliminary"]}).resample("MS").sum()
    q["year"] = q.index.year
    return q.rename_axis("month").reset_index()


def weather_daily():
    wd = weather().resample("D").agg({"wind_speed_ms": "mean", "gust_ms": "max", "pressure_hpa": ["mean", "min"],
                                      "air_temp_c": "mean", "water_temp_c": "mean"})
    wd.columns = ["wind_mean", "gust_max", "pressure_mean", "pressure_min", "air_temp", "water_temp"]
    return with_dates(wd.dropna(how="all"))


def weather_missing():
    missing = (weather().isna().mean() * 100).round(2).rename(WEATHER_NAMES).sort_values()
    return missing.rename_axis("variable").rename("missing_pct").reset_index()


def events(kind):
    ev = pd.read_csv(DATA / f"Sagar Patel/extreme_{kind}_events.csv", parse_dates=["peak_time_utc"])
    ev["storm"] = [STORMS.get((kind, r), "") for r in ev["rank"]]
    ev["label"] = [f"#{r.rank}: {r.peak_time_local[:10]}, {r.peak_level_m:.3f} m" + (f", {r.storm}" if r.storm else "")
                   for r in ev.itertuples()]
    return ev


def event_windows():
    # Six-minute water level, pressure and wind for 3 days either side of the top 10 events
    wl, wx = tide()[["water_level_m"]].dropna(), weather()[["pressure_hpa", "wind_speed_ms", "gust_ms"]]
    windows = []
    for kind in ["high", "low"]:
        for e in events(kind).head(10).itertuples():
            a, b = e.peak_time_utc - pd.Timedelta(days=3), e.peak_time_utc + pd.Timedelta(days=3)
            windows.append(wl.loc[a:b].join(wx.loc[a:b]).assign(kind=kind, rank=e.rank))
    return pd.concat(windows).reset_index()


def storm_records():
    units = {"K": 1e3, "M": 1e6, "B": 1e9}
    storms = pd.read_csv(DATA / "Jungho An/noaa_ocean_city_storm_records.csv", parse_dates=["begin_utc"])
    storms["damage_usd"] = storms["DAMAGE_PROPERTY"].fillna("0K").map(lambda v: float(v[:-1]) * units.get(v[-1], 1))
    return storms.rename(columns={"YEAR": "year", "EVENT_TYPE": "type"})[["begin_utc", "year", "type", "damage_usd"]]


TABLES = {"tide_daily": tide_daily, "tide_quality_monthly": tide_quality_monthly, "weather_daily": weather_daily,
          "weather_missing": weather_missing, "events_high": lambda: events("high"), "events_low": lambda: events("low"),
          "event_windows": event_windows, "storm_records": storm_records}


@st.cache_data(show_spinner=False)
def load(name):
    return TABLES[name]()


def years():
    st.session_state.setdefault("yr", (2002, 2026))
    st.session_state.yr = st.sidebar.slider("Years", 2002, 2026, st.session_state.yr)
    st.sidebar.caption('Changes the interactive sections only. "Results from Objective" sections are static findings.')
    return st.session_state.yr


def by_year(df, yr):
    return df[df["year"].between(*yr)]


def kpis(items):
    for col, (label, value) in zip(st.columns(len(items)), items):
        col.container(border=True).metric(label, value)


def show(fig, note, height=380):
    # Each chart sits in a bordered card, like the static figures in gallery()
    fig.update_layout(template="plotly_white", height=height, margin=dict(l=10, r=10, t=50, b=10),
                      legend=dict(orientation="h", y=-0.15))
    with st.container(border=True):
        st.plotly_chart(fig, use_container_width=True)
        st.caption(note)


def section(title, note, static=False):
    st.divider()
    st.header(title)
    st.caption(note)
    if static:
        st.info("Static findings: these results come from the completed analysis for this objective. "
                "They do not change when you move the year slider or the filters above.")


@st.cache_data(show_spinner=False)
def image_src(file):
    path = DATA / file
    kind = "svg+xml" if path.suffix.lower() == ".svg" else path.suffix.lower().lstrip(".").replace("jpg", "jpeg")
    return f"data:image/{kind};base64," + base64.b64encode(path.read_bytes()).decode()


def gallery(figures, cols=2):
    # A grid of bordered cards. Cards in a row share one height, and images in a grid
    # share one display height, so titles and captions line up.
    img_height = {1: "auto", 2: "320px", 3: "240px"}.get(cols, "200px")
    cards = "".join(
        f'<div class="fig-card"><img src="{image_src(file)}" alt="{escape(title)}" style="height: {img_height};">'
        f'<div class="fig-title">{escape(title)}</div><div class="fig-note">{escape(note)}</div></div>'
        for file, title, note in figures)
    st.markdown(f'<div class="fig-grid" style="grid-template-columns: repeat({cols}, minmax(0, 1fr));">{cards}</div>',
                unsafe_allow_html=True)
