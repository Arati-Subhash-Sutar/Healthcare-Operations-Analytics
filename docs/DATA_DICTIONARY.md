# Data Dictionary

## 1. Source Tables (`hospital_ops.db`)
* **`admissions`** (15,757 rows): Inpatient & emergency cardiac admissions at Hero DMC Heart Institute, Ludhiana.
* **`pollution`** (737 rows): Daily ambient air quality logs (AQI, PM2.5, PM10, NO2, CO) for Ludhiana.
* **`mortality`** (359 rows): Clinical mortality registry records.

## 2. Core & Engineered Columns

| Column Name | Type | Source | Description |
| :--- | :--- | :--- | :--- |
| `sno` | Integer | Raw | Unique admission serial identifier |
| `mrd_no` | String | Raw | Patient Medical Record Number (used for repeat visit tracking) |
| `admission_date` | Date | Engineered | Parsed admission date (`DD/MM/YYYY` converted via Pandas) |
| `locality` | String | Engineered | Mapped from `rural` (`U` -> Urban, `R` -> Rural) |
| `adm_type` | String | Engineered | Mapped from admission pathway (`E` -> Emergency, `O` -> OPD) |
| `duration_of_stay` | Integer | Raw | Total hospital stay in days |
| `icu_stay` | Integer | Raw | Days spent in the Intensive Care Unit |
| `icu_share` | Float | Engineered | Ratio of `icu_stay / duration_of_stay` |
| `outcome` | String | Raw | Discharge status (`DISCHARGE`, `DAMA`, `EXPIRY`) |
| `comorbidity_count` | Integer | Engineered | Total count of chronic conditions (`DM`, `HTN`, `CAD`, `CKD`, `Heart Failure`, `STEMI`) |
| `risk_group` | String | Engineered | Clinical risk bucket (`Low (0)`, `Moderate (1-2)`, `High (3+)`) |
| `aqi` | Float | Joined | Daily Air Quality Index matched on admission date |
| `aqi_bucket` | String | Engineered | Indian CPCB AQI category (`Good/Satisfactory`, `Moderate`, `Poor`, `Very Poor/Severe`) |
| `ef` | Float | Raw | Left Ventricular Ejection Fraction (%) |
| `creatinine` | Float | Raw | Serum Creatinine level (mg/dL) |
