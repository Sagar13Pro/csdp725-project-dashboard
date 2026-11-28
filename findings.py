# Fixed results reported by each team member. These do not depend on the year slider.
import pandas as pd

OBJECTIVES = [
    (
        "1 - Storm forecasting",
        "Jungho An",
        "Weather data collected; random forest storm forecasts tested.",
    ),
    (
        "2 - Tide data cleaning",
        "Teana Atia",
        "Gaps checked and handled with NOAA guidance; 2,116,393 clean readings.",
    ),
    (
        "3 - Extreme water events",
        "Sagar Patel",
        "234 high and 307 low events compared with wind and pressure.",
    ),
    (
        "4 - Analysis and prediction",
        "Devika Paranjpe",
        "Tide and weather patterns; random forest tide models.",
    ),
]

# Storm names for the ranked extreme events, checked against NWS / NOAA and news reports
STORMS = {
    ("high", 1): "Hurricane Sandy",
    ("high", 2): "November 2006 nor'easter",
    ("high", 3): "Nor'easter with remnants of Hurricane Ida",
    ("high", 4): "September 2026 nor'easter",
    ("high", 5): "March 2013 nor'easter",
    ("high", 6): "Tropical Storm Melissa (offshore)",
    ("high", 7): "Hurricane Erin (offshore)",
    ("high", 8): "Blizzard of January 2016",
    ("high", 9): "May 2008 nor'easter",
    ("high", 10): "Mid-October 2009 onshore winds",
    ("high", 11): "October 2025 nor'easter",
    ("high", 12): "October 2021 coastal storm",
    ("high", 13): "Nor'easter with Hurricane Joaquin offshore",
    ("high", 14): "Remnants of Hurricane Ian",
    ("high", 15): "Hurricane Irene",
    ("high", 16): "January 2017 nor'easter",
    ("high", 17): "September 2018 onshore winds",
    ("high", 25): "Tropical Storm Ophelia",
    ("high", 32): "Hurricane Isabel",
    ("high", 37): "May 2022 nor'easter",
    ("high", 39): "Hurricane Dorian (offshore)",
    ("high", 191): "January 2018 winter storm",
    ("low", 1): "After the January 2018 winter storm",
}

DATASETS = pd.DataFrame(
    {
        "Dataset": ["Tide (water level)", "Weather", "Storm records"],
        "Source": [
            "NOAA CO-OPS station 8570283",
            "Ocean City weather station (NOAA)",
            "NOAA NCEI Storm Events",
        ],
        "Period": ["Aug 2002 – Oct 2026", "Jul 2008 – Dec 2025", "2008 – 2025"],
        "Variables": [
            "Water level (m above MLLW), quality flags",
            "Wind, gust, direction, pressure, air and water temperature",
            "Storm type, time, damage",
        ],
        "Used in": ["Objectives 2, 3, 4", "Objectives 1, 3, 4", "Objective 1"],
    }
)

# Objective 1 (Jungho An): storm prediction report
OBJ1_DAY = pd.DataFrame(
    {
        "Metric": [
            "Storm days",
            "Detected",
            "Missed",
            "False alarms",
            "Precision",
            "Recall",
            "ROC AUC",
        ],
        "1-day lead": ["13", "0", "13", "14", "0.0%", "0.0%", "0.636"],
        "3-day lead": ["13", "0", "13", "14", "0.0%", "0.0%", "0.505"],
    }
)
OBJ1_WINDOW = pd.DataFrame(
    {
        "Metric": [
            "Storm windows",
            "Detected",
            "Missed",
            "False alarms",
            "Precision",
            "Recall",
            "ROC AUC",
        ],
        "1-day": ["13", "0", "13", "22", "0.0%", "0.0%", "0.587"],
        "3-day": ["33", "13", "20", "327", "3.8%", "39.4%", "0.588"],
        "7-day": ["73", "38", "35", "378", "9.1%", "52.1%", "0.571"],
    }
)
OBJ1_CONCLUSION = (
    "Conclusion: weather-only models did not reliably predict the next storm. "
    "Precision was 3.8% for 3-day and 9.1% for 7-day windows."
)

# Objective 2 (Teana Atia): cleaning report and handoff report
OBJ2_KPIS = [
    ("Raw records", "2,117,730"),
    ("Timestamps added", "2,670"),
    ("Values filled", "186"),
    ("Values left missing", "4,007"),
    ("Final readings", "2,116,393"),
]
OBJ2_DATASETS = pd.DataFrame(
    {
        "Dataset": ["Full six-minute timeline", "Available water levels only"],
        "Rows": ["2,120,400", "2,116,393"],
        "Missing water level": ["4,007", "0"],
        "Use for": ["Gap checks, time-aware processing", "Statistics, charts, models"],
    }
)
OBJ2_GAPS = (
    "- **< 3 hours:** interpolated\n"
    "- **3 hours – 3 days:** checked with predictions / nearby stations\n"
    "- **> 3 days** (Mar 20 – Apr 6, 2006): left missing after checking the Lewes, DE station"
)

# Objective 4 (Devika Paranjpe): merged-data notebook
OBJ4_KPIS = [
    ("Matched readings", "367,999"),
    ("Next-day tide error (m)", "0.063"),
    ("Regression R²", "0.71"),
    ("Extreme tide precision", "95%"),
    ("Extreme tide recall", "90%"),
]
OBJ4_NOTES = (
    "- **Random forest regression** on daily data predicts the next day's highest tide (MAE 0.063 m, R² 0.706).\n"
    "- **Random forest classifier** detects extreme tides (top 1% of the merged data): "
    "406 caught, 45 missed, 20 false alarms; F1 = 0.93."
)

# Static figures: (file in data/, title, what the chart is for)
FIGURES = {
    "Jungho An": [
        ("Jungho An/roc_comparison.png", "ROC curves, 1-day vs 3-day lead",
         "How well the model separates storm days from normal days. A curve close to the diagonal line means "
         "the model is close to guessing."),
        ("Jungho An/precision_recall_comparison.png", "Precision-recall curves",
         "How many forecast storms were real storms (precision) against how many real storms were caught (recall)."),
        ("Jungho An/confusion_matrix_1day.png", "Confusion matrix, 1-day lead",
         "Counts of storms caught, storms missed and false alarms when forecasting one day ahead."),
        ("Jungho An/confusion_matrix_3day.png", "Confusion matrix, 3-day lead",
         "The same counts when forecasting three days ahead."),
    ],
    "Teana Atia": [
        ("Teana Atia/033_0_Water_Level_Comparison_Ocean_City_vs_Lewes_March_1_3_2006.png",
         "Ocean City vs Lewes water levels, March 1–3, 2006",
         "Compares Ocean City with the nearby Lewes, DE station before the 2006 gap, to check whether Lewes "
         "can be used to judge the missing period."),
        ("Teana Atia/039_0_Time_Lag_Analysis_Ocean_City_vs_Lewes.png", "Time lag between Ocean City and Lewes",
         "Finds the time difference between the tide at the two stations, needed before comparing them."),
        ("Teana Atia/045_0_NOAA_Tide_Data_Availability_January_2016.png", "Tide data availability, January 2016",
         "Shows which times in January 2016 have tide readings, to locate the gaps in that month."),
        ("Teana Atia/048_0_January_2016_NOAA_Water_Levels_and_Missing_Measurements.png",
         "Water levels and missing readings, January 2016",
         "Water levels for the month with the missing readings marked."),
        ("Teana Atia/058_0_Remaining_Missing_Water_Level_Measurements_January_2016.png",
         "Remaining missing readings, January 2016",
         "The missing readings still left in January 2016 after the first cleaning step."),
        ("Teana Atia/070_0_January_12_2016_Missing_Water_Level_Measurements.png",
         "Missing readings, January 12, 2016",
         "A close look at the gap on January 12, 2016."),
        ("Teana Atia/083_0_January_13_2016_Remaining_Missing_Water_Levels.png",
         "Remaining missing readings, January 13, 2016",
         "A close look at the gap still left on January 13, 2016."),
        ("Teana Atia/088_0_January_13_2016_Actual_vs_Predicted_Water_Levels.png",
         "Actual vs predicted water levels, January 13, 2016",
         "Compares measured water levels with NOAA's predicted tide, used to check how the gap was handled."),
    ],
    "Sagar Patel": [
        ("Sagar Patel/04_events_vs_weather.png", "Events against pressure, wind speed and wind direction",
         "Every high and low event compared with the weather at the time. Water level is shown as the difference "
         "from the normal tide. This chart adds wind speed, which the interactive charts above do not show."),
    ],
    "Devika tide": [
        ("Devika Paranjpe/1_tide_007_0_Water_Level_Distribution.png", "Water level distribution",
         "How often each water level occurs across all readings."),
        ("Devika Paranjpe/1_tide_020_0_Monthly_Average_Tide_Levels.png", "Monthly average water level",
         "Average water level for each calendar month, to show the yearly cycle."),
        ("Devika Paranjpe/1_tide_023_0_Seasonal_Tide_Distribution.png", "Water level by season",
         "The spread of water levels in each season."),
        ("Devika Paranjpe/1_tide_025_0_Annual_Mean_Water_Levels.png", "Annual mean water level",
         "Average water level for each year, to show the long-term change."),
        ("Devika Paranjpe/1_tide_027_0_Long_Term_Tide_Trend.png", "Long-term trend (12-month moving average)",
         "Averages each 12 months together so the seasons cancel out and the long-term trend is clear."),
        ("Devika Paranjpe/1_tide_029_0_Time_Series_Decomposition.png", "Time series decomposition",
         "Splits the water level into a trend, a repeating seasonal cycle and the remaining variation."),
    ],
    "Devika weather": [
        ("Devika Paranjpe/2_weather_011_0_Annual_Average_Air_Temperature.png", "Annual average air temperature",
         "Average air temperature for each year."),
        ("Devika Paranjpe/2_weather_014_0_Annual_Average_Water_Temperature.png", "Annual average water temperature",
         "Average sea water temperature for each year."),
        ("Devika Paranjpe/2_weather_016_0_Annual_Average_Wind_Speed.png", "Annual average wind speed",
         "Average wind speed for each year."),
        ("Devika Paranjpe/2_weather_018_0_Annual_Average_Pressure.png", "Annual average pressure",
         "Average air pressure for each year."),
        ("Devika Paranjpe/2_weather_020_0_Monthly_Wind_Speed.png", "Monthly wind speed",
         "Average wind speed for each calendar month, to show the windy and calm parts of the year."),
        ("Devika Paranjpe/2_weather_023_2_Wind_Speed_by_Season.png", "Wind speed by season",
         "The spread of wind speeds in each season."),
        ("Devika Paranjpe/2_weather_025_0_Weather_Variable_Correlations.png", "Weather variable correlations",
         "How strongly each pair of weather variables move together (1 = always together, −1 = always opposite)."),
    ],
    "Devika models": [
        ("Devika Paranjpe/3_merged_013_0_Tide_and_Weather_Correlations.png",
         "Tide and weather correlations (merged data)",
         "How strongly water level moves with each weather variable, used to choose the model inputs."),
        ("Devika Paranjpe/3_merged_033_0_Extreme_Tide_Classifier_Confusion_Matrix.png",
         "Extreme tide classifier results",
         "Counts of extreme tides caught, missed and false alarms by the random forest classifier."),
    ],
}
