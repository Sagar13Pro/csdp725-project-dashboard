# Ocean City Tide and Weather Dashboard

Interactive Streamlit dashboard for the CSDP 725 Big Data Analytics project, **Ocean City Tide and Weather Data
Analysis**. It brings together the results of all four project objectives: tide data cleaning, storm forecasting,
extreme water level events, and tide and weather patterns at Ocean City, Maryland (NOAA station 8570283, 2002–2026).

Team: Devika Paranjpe, Jungho An, Sagar Patel, Teana Atia.
Dashboard design: Sagar Patel.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/), the Python package manager. On Windows:
  `winget install astral-sh.uv`
- uv installs Python 3.13 and the packages (Streamlit, pandas, Plotly) by itself. No manual virtual environment is
  needed.

## Run

In this folder:

```
uv run streamlit run app.py
```

The dashboard opens at http://localhost:8501.

- The first run installs the packages listed in `pyproject.toml`, using the exact versions in `uv.lock`.
- The first page load takes about 10 seconds while the tide and weather files are read. After that the data is kept
  in memory and pages open quickly.
- Stop the dashboard with `Ctrl + C` in the terminal.

## Run with Docker

This needs [Docker Desktop](https://www.docker.com/products/docker-desktop/) and does not need uv or Python on
your computer. Run the commands in this folder.

**Option 1: Docker Compose (for editing).** The folder is shared with the container, so saved changes to the code
or the data files show in the browser without rebuilding.

```
docker compose up --build
```

Stop it with `Ctrl + C`, then remove the container with `docker compose down`.

**Option 2: a standalone image (for sharing).** The code and the data files are copied into the image, so it runs
anywhere without this folder.

```
docker build -t ocean-city-dashboard .
docker run --rm -p 8501:8501 ocean-city-dashboard
```

Stop it with `Ctrl + C`. After changing the code or a data file, run `docker build` again.

In both cases the dashboard opens at http://localhost:8501.

- The first build downloads Python 3.13 and the packages, so it takes a few minutes. Later builds reuse them.
- The image is large because it includes the tide and weather files (about 250 MB on their own).
- The container keeps its Python packages in `/opt/venv`, so it never touches the `.venv` folder that uv makes
  on your computer.

## Folder structure

```
dashboard/
├── app.py              Page menu, sidebar team list and page style
├── common.py           Reads the data files, builds the daily and monthly tables, shared chart helpers
├── findings.py         Fixed results from each member (numbers, tables, storm names, chart captions)
├── views/              One file per page
│   ├── overview.py
│   ├── data.py
│   ├── objective1.py … objective4.py
├── data/               Team files, one folder per member (CSV files and charts)
├── pyproject.toml      Python version and packages
├── uv.lock             Exact package versions (created by uv)
├── .python-version     Python version used by uv (3.13)
├── .streamlit/         Streamlit settings (config.toml)
├── Dockerfile          Builds the Docker image
├── docker-compose.yml  Runs the image with this folder shared (Docker Compose)
├── .dockerignore       Files left out of the image (.venv, __pycache__)
└── LICENSE             MIT License
```

## Data files

| Member | Files in `data/` |
|---|---|
| Teana Atia | `NOAA_OceanCity_Tide_Prepared_2002_2026.csv` (cleaned six-minute tide data with gaps marked) and 8 cleaning charts |
| Jungho An | `weather_oceancity.csv` (six-minute weather data), `noaa_ocean_city_storm_records.csv` and 4 model charts |
| Sagar Patel | `extreme_high_events.csv`, `extreme_low_events.csv` and the events vs weather chart (the other notebook charts are shown as interactive charts) |
| Devika Paranjpe | 15 charts from the tide, weather and merged-data notebooks |

To update the dashboard, replace a file in `data/` with the new version under the same name and restart the app.
Weather missing-value codes (99, 999, 9999) are removed when the file is read.

## Pages

| Section | Page | Owner | Interactive section |
|---|---|---|---|
| Overview | Project overview | All | Key numbers, daily water level with extreme events, yearly trend, events per year |
| Overview | Data at a glance | All | Tide and weather readings per year, data sources |
| Objectives | 1 · Storm forecasting | Jungho An | Storm records by type and year, property damage, missing weather data |
| Objectives | 2 · Tide data cleaning | Teana Atia | Missing, flagged and preliminary tide readings by month |
| Objectives | 3 · Extreme water events | Sagar Patel | Events by type and season, wind and pressure charts, top 10 table, event close-up |
| Objectives | 4 · Analysis & prediction | Devika Paranjpe | Tide and weather patterns for the selected years |

Each objective page has two parts:

- **Interactive section**: built from the data. It changes with the year slider in the sidebar and the filters on
  the page.
- **Results from Objective N**: static findings from that member's completed work (numbers, tables and their
  original charts). These do not change with the year slider.

Every chart has a short note under it that says what it shows. The notes for the interactive charts are in the
page files in `views/`, and the titles and notes for the static charts are in `FIGURES` in `findings.py`.

## Notes

- Water levels are in metres above Mean Lower Low Water (MLLW).
- Weather data covers July 2008 to December 2025, so weather charts are empty for other years.
- The tide and weather CSV files are larger than 100 MB, which is GitHub's file size limit. To put the dashboard
  online, these two files need extra handling (for example, compressing them).

## License

The code is released under the [MIT License](LICENSE), © 2026 Devika Paranjpe, Jungho An, Sagar Patel and
Teana Atia.

The tide, weather and storm data come from NOAA (CO-OPS station 8570283 and NCEI Storm Events) and are in the
public domain as US government works. The MIT License does not apply to them.
