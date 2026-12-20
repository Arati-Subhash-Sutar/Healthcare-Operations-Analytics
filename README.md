# Indian Hospital Patient Flow, Readmission Risk & Air Pollution Analytics

An end-to-end healthcare operations and clinical analytics project analyzing **15,757 cardiac hospital admissions** from Hero DMC Heart Institute (Ludhiana, Punjab) joined with daily ambient air pollution logs.

## Tech Stack & Architecture
* **Database & Querying:** SQLite (`hospital_ops.db`), SQL (CTEs, `LEFT JOIN`, Window Functions)
* **Data Engineering & Math:** Python, Pandas, NumPy (`np.select`, `np.where`)
* **Statistical Visualization:** Matplotlib, Seaborn (300 DPI publication visuals)

```text
Raw CSVs (Admissions, Pollution, Mortality)
       │
       ▼  [src/db_setup.py]
SQLite Relational Database (hospital_ops.db)
       │
       ▼  [sql/analytical_queries.sql + src/transform.py]
Cleaned & Feature-Engineered Dataset (Comorbidity Risk + CPCB AQI Buckets)
       │
       ▼  [notebooks/01_eda_storytelling.ipynb]
Executive Statistical Visuals (visuals/*.png)
```

---

## Key Findings & Visual Insights

### 1. Emergency Admissions & Comorbidity Risk Drive Mortality
* **69% of all admissions** arrive via Emergency (`E`), with an average length of stay of **7.0 days** (vs. 5.0 days for scheduled OPD).
* Patients with **3+ chronic conditions** (`High Risk`) experience significantly longer ICU stays and **>11% Emergency mortality**—nearly 17x higher than OPD visits.

![Comorbidity Risk Impact](visuals/01_comorbidity_risk_impact.png)

### 2. Air Quality (AQI) Spikes Correlate with Emergency Cardiac Surges
* Joining hospital logs with Ludhiana air quality data (`6,546 matched admissions`) shows upward pressure on daily Emergency cardiac visits once AQI crosses the **CPCB Poor threshold (>200)**.

![Pollution Impact](visuals/02_pollution_er_impact.png)

### 3. Seasonal & Early-Week Bed Bottlenecks
* Hospital bed demand peaks during **winter smog months (November–February)** and early weekdays (**Monday–Wednesday**), creating predictable ICU staffing bottlenecks.

![Seasonal Bottleneck Heatmap](visuals/03_seasonal_bottleneck_heatmap.png)

### 4. Clinical Biomarker Thresholds (`EF` & `Creatinine`)
* Patients ending in critical outcomes (`EXPIRY`) exhibit markedly lower **Ejection Fraction (`<40%`)** and elevated **Serum Creatinine**, providing clear early-triage warning thresholds.

![Biomarker Outcomes](visuals/04_biomarker_outcomes.png)

---

## Operational Recommendations
1. **Dynamic Winter ICU Staffing:** Increase cardiac ICU nurse-to-bed ratios by 15–20% during November–February and on Mondays/Tuesdays.
2. **AQI Early-Warning Protocol:** Trigger automated outpatient tele-follow-ups for `High Risk (3+)` cardiac patients whenever local AQI exceeds 200.
3. **Rapid Triage Flagging:** Flag Emergency arrivals with `EF < 40%` and elevated `Creatinine` for immediate cardiology consults.

---

## How to Run Locally
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Build the SQLite database from raw CSVs
python src/db_setup.py

# 3. Verify SQL extraction & feature engineering
python src/transform.py
```
