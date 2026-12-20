import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "hospital_ops.db"
SQL_PATH = BASE_DIR / "sql" / "analytical_queries.sql"


def load_query(name):
    text = SQL_PATH.read_text(encoding="utf-8")
    parts = text.split("-- name:")
    for part in parts[1:]:
        lines = part.strip().splitlines()
        if lines[0].strip() == name:
            return "\n".join(lines[1:]).strip()
    raise ValueError(f"Query {name} not found")


def get_clean_data():
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql_query(load_query("admissions_with_pollution"), conn)
        readm = pd.read_sql_query(load_query("readmission_tracking"), conn)

    # bring in repeat visit flags
    readm_cols = ["sno", "visit_number", "is_repeat_patient", "prev_discharge_date"]
    df = df.merge(readm[readm_cols], on="sno", how="left")

    # convert text biomarkers like 'EMPTY' to NaN
    num_cols = [
        "age", "duration_of_stay", "icu_stay", "hb", "tlc",
        "platelets", "glucose", "creatinine", "ef",
        "aqi", "pm25_avg", "pm10_avg", "no2_avg", "co_avg"
    ]
    for col in num_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Indian datasets use DD/MM/YYYY format
    df["admission_date"] = pd.to_datetime(df["doa"], dayfirst=True, errors="coerce")
    df["month"] = df["admission_date"].dt.month_name()
    df["month_num"] = df["admission_date"].dt.month
    df["day_name"] = df["admission_date"].dt.day_name()

    # count how many chronic conditions each patient has
    conditions_list = ["dm", "htn", "cad", "ckd", "heart_failure", "stemi"]
    for c in conditions_list:
        df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)

    df["comorbidity_count"] = df[conditions_list].sum(axis=1).astype(int)

    df["risk_group"] = np.select(
        [df["comorbidity_count"] == 0, df["comorbidity_count"] <= 2, df["comorbidity_count"] >= 3],
        ["Low (0)", "Moderate (1-2)", "High (3+)"],
        default="Unknown"
    )

    # bucket AQI using Indian CPCB brackets
    df["aqi_bucket"] = np.select(
        [df["aqi"] <= 100, df["aqi"] <= 200, df["aqi"] <= 300, df["aqi"] > 300],
        ["Good/Satisfactory", "Moderate", "Poor", "Very Poor/Severe"],
        default="Missing"
    )

    # readable labels for charts
    df["locality"] = df["rural"].map({"U": "Urban", "R": "Rural"}).fillna("Unknown")
    df["adm_type"] = df["admission_type"].map({"E": "Emergency", "O": "OPD"}).fillna("Other")
    df["icu_share"] = np.where(
        df["duration_of_stay"] > 0,
        (df["icu_stay"] / df["duration_of_stay"]).round(2),
        0
    )

    return df


if __name__ == "__main__":
    data = get_clean_data()
    print("Rows and cols:", data.shape)
    print("\nRisk groups:\n", data["risk_group"].value_counts())
    print("\nAQI buckets:\n", data["aqi_bucket"].value_counts())
