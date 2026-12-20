# Indian Hospital Patient Flow, Readmission & Air Pollution Analysis

I built this end-to-end data analytics project to practice **SQL, Python, Pandas, NumPy, Matplotlib, and Seaborn** on a real-world Indian healthcare dataset. The analysis covers **15,757 cardiac admissions** from Hero DMC Heart Institute (Ludhiana, Punjab) joined with daily city air pollution logs.

## How the Project Works
1. **Database Setup (`src/db_setup.py`):** Loads the raw CSV files into a local SQLite database (`hospital_ops.db`) with standardized column names.
2. **SQL Querying (`sql/analytical_queries.sql`):** Uses `CTEs`, `LEFT JOIN`, and window functions (`LAG`, `ROW_NUMBER`) to track repeat patients and match admissions with daily AQI records.
3. **Data Cleaning & Feature Engineering (`src/transform.py`):** Cleans messy text entries in lab columns, groups chronic conditions into risk tiers (`Low`, `Moderate`, `High`), and buckets AQI using Indian CPCB standards.
4. **Visual Storytelling (`notebooks/01_eda_storytelling.ipynb`):** Generates 300 DPI statistical charts saved in `visuals/`.

---

## Key Charts & Findings

### 1. Comorbidity Load vs. ICU Stay & Mortality
Emergency admissions account for **69% of hospital volume**, and patients with **3+ chronic conditions** face **>11% Emergency mortality** alongside longer ICU stays.

![Comorbidity Risk Impact](visuals/01_comorbidity_risk_impact.png)

### 2. Air Pollution (AQI) vs. Emergency Cardiac Visits
Matching admissions with Ludhiana air quality data (`6,546` rows) shows higher daily Emergency cardiac visits when AQI rises above **200**.

![Pollution Impact](visuals/02_pollution_er_impact.png)

### 3. Seasonal & Day-of-Week Bed Demand
Hospital admissions peak during **winter months (November–February)** and early in the week (**Monday–Wednesday**).

![Seasonal Bottleneck Heatmap](visuals/03_seasonal_bottleneck_heatmap.png)

### 4. Lab Biomarkers Across Outcomes (`EF` & `Creatinine`)
Critical outcomes (`EXPIRY`) cluster heavily among patients with **Ejection Fraction below 40%** and elevated **Serum Creatinine**.

![Biomarker Outcomes](visuals/04_biomarker_outcomes.png)

---

## Project Structure
* `docs/` — Business Requirements Document (`BRD.md`), `DATA_DICTIONARY.md`, and `EXECUTIVE_SUMMARY.md`
* `sql/` — SQL queries (`analytical_queries.sql`)
* `src/` — Python scripts for SQLite ingestion (`db_setup.py`) and Pandas/NumPy cleaning (`transform.py`)
* `notebooks/` — Jupyter Notebook with full EDA and chart code
* `visuals/` — Exported 300 DPI PNG charts

## How to Run Locally
```bash
pip install -r requirements.txt
python src/db_setup.py
python src/transform.py
```
