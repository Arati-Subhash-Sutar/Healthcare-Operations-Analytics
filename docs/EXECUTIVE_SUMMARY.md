# Executive Summary: Hospital Operations & Pollution Analysis

## Overview
For this project, I analyzed **15,757 cardiac hospital admissions** from Hero DMC Heart Institute in Ludhiana and matched them with **737 days of local air quality data** (`6,546` admissions had matching daily AQI records).

---

## Main Findings
* **Emergency Visits Make Up Most of the Load:** About **69% of all admissions** (`10,924` visits) came through the Emergency Room rather than scheduled OPD. Emergency patients stayed an average of **7.0 days** compared to **5.0 days** for OPD patients.
* **Multiple Chronic Conditions Drive Mortality:** Patients with **3 or more chronic conditions** (`High Risk`) spent more time in the ICU and had an Emergency mortality rate above **11%**—nearly 17 times higher than OPD visits (`~0.6%`).
* **Winter & Early-Week Crunches:** Admissions peak between **November and February** and are consistently highest from **Monday to Wednesday**.
* **Air Pollution & ER Visits:** Once Ludhiana's AQI crosses the Indian CPCB **Poor threshold (>200)**, daily Emergency cardiac admissions show a noticeable upward trend.
* **Lab Warning Signs:** Patients whose stays ended in `EXPIRY` had noticeably lower **Ejection Fraction (`<40%`)** and higher **Serum Creatinine** levels on admission.

---

## Practical Recommendations
1. **Adjust ICU Staffing in Winter:** Plan for 15–20% higher ICU nurse coverage during November–February and on Mondays/Tuesdays.
2. **AQI Alerts for High-Risk Patients:** Send automated SMS or phone check-ins to patients with `3+` chronic conditions whenever city AQI crosses 200.
3. **Fast-Track Triage for Low EF / High Creatinine:** Flag incoming Emergency patients with `EF < 40%` and elevated Creatinine for immediate cardiology review.
4. **Counseling to Reduce DAMA:** Offer early financial and treatment counseling to moderate-risk patients so fewer leave Against Medical Advice (`DAMA`).
