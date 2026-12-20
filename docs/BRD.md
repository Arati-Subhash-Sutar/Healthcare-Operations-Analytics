# Business Requirements Document (BRD)
**Project Title:** Indian Tertiary Cardiac Care Operations, Readmission Risk & Environmental Impact Analytics  
**Author:** Arati Sutar
**Domain:** Healthcare Operations & Clinical Analytics (India)  
**Data Sources:** Hero DMC Heart Institute, Ludhiana (`Admissions`, `Mortality`, `Daily Air Pollution`)  
**Tech Stack:** SQL (SQLite), Python (Pandas, NumPy, Matplotlib, Seaborn)  

---

## 1. Executive Summary & Business Problem
Tertiary cardiac hospitals in North India experience severe seasonal surges in Emergency Room (ER) admissions, high Intensive Care Unit (ICU) utilization, and costly 30-day patient readmissions. Leadership currently operates with siloed admission, mortality, and environmental logs, lacking an integrated analytical pipeline to predict bed bottlenecks, reduce Against Medical Advice (DAMA) discharges, and quantify how severe air pollution days impact acute cardiac events.

## 2. Project Scope & Data Architecture
* **In-Scope:** Multi-table relational ingestion (Admissions + Mortality + Pollution), longitudinal patient readmission tracking via `MRD No.`, clinical biomarker profiling, and statistical visualization.
* **Out-of-Scope:** Real-time hospital EHR API integration and patient-identifiable PII exposure.

## 3. Core Key Performance Indicators (KPIs)
1. **30-Day Readmission Rate (%):** Percentage of discharged patients returning within 30 days.
2. **Average Length of Stay (ALOS) & ICU Share (%):** Mean total hospital days vs. intensive care unit days (`duration of intensive unit stay`).
3. **DAMA Rate (%):** Share of patients leaving *Discharged Against Medical Advice* (a major operational and financial leakage metric in Indian hospitals).
4. **In-Hospital Mortality Rate (%):** Share of admissions resulting in `EXPIRY`, segmented by admission type and comorbidity load.
5. **Pollution-Induced ER Surge (%):** Percentage increase in Emergency cardiac admissions on days when PM2.5 / AQI exceeds safe thresholds.

## 4. Analytical Business Questions (8 Deep-Dive Tracks)
1. **Admission Pathways & Locality:** How do Length of Stay and ICU requirements differ between Emergency (`E`) vs. OPD (`O`) admissions and Rural (`R`) vs. Urban (`U`) patients?
2. **Longitudinal Readmission Tracking:** Using window functions (`LAG`), what percentage of patients return within 30 days, and which primary diagnosis (`STEMI`, `HEART FAILURE`, `CAD`) has the fastest bounce-back time?
3. **Comorbidity Stacking Impact:** How does having multiple chronic conditions (e.g., Diabetes + Hypertension + CKD) exponentially increase ICU stay duration and mortality risk?
4. **DAMA (Against Medical Advice) Profiling:** Which age groups, localities (Rural vs. Urban), and admission types have the highest DAMA rates?
5. **Clinical Biomarker Thresholds:** How do admission lab values (`Creatinine`, `Hemoglobin`, `Ejection Fraction`) distribute across normal discharge vs. critical expiry outcomes?
6. **Environmental & Air Pollution Correlation:** Do spikes in Ludhiana's PM2.5, PM10, or CO levels lead to an immediate (0–3 day lag) surge in Emergency cardiac admissions?
7. **Seasonal & Day-of-Week Bottlenecks:** Which months (e.g., winter smog vs. summer) and days of the week create peak bed occupancy?
8. **Mortality Cross-Validation:** Cross-referencing `HDHI Mortality Data` against `HDHI Admission data` to audit high-risk admission profiles.

## 5. Deliverables & Success Criteria
* **Relational Database:** Clean SQLite database (`hospital_ops.db`) populated via automated Python ingestion.
* **SQL Repository:** Modular `.sql` scripts using CTEs, multi-table JOINs, and Window Functions.
* **Python ETL & Feature Engineering:** Reusable `src/` modules calculating comorbidity indices and Z-score pollution anomalies.
* **Visual Storytelling Suite:** 6–8 publication-grade, 300 DPI Seaborn/Matplotlib charts embedded in a comprehensive GitHub `README.md` and `Executive_Summary.md`.
