# Business Requirements Document (BRD)

**Project:** Indian Hospital Patient Flow, Readmission & Air Pollution Analysis  
**Author:** Arati Subhash Sutar  
**Dataset:** Hero DMC Heart Institute, Ludhiana (Admissions, Mortality & Air Quality Logs)  
**Tools Used:** SQLite, SQL, Python (Pandas, NumPy, Matplotlib, Seaborn)  

---

## 1. Background & Problem Statement
Cardiology hospitals in North India deal with heavy Emergency Room traffic, repeat admissions, and seasonal spikes during winter months. Right now, admission records, mortality logs, and city air quality data sit in separate files. The goal of this project is to combine these three sources to see what drives long hospital stays, ICU usage, and high mortality rates.

## 2. Project Goals
* Combine patient admission logs with Ludhiana's daily air pollution records using SQL.
* Track repeat visits per patient (`MRD No.`) to see how often patients return.
* Measure how chronic conditions (Diabetes, Hypertension, CAD, CKD, Heart Failure, STEMI) affect ICU days and patient outcomes.
* Build clear statistical charts to highlight hospital bottlenecks and high-risk patient groups.

## 3. Metrics Tracked
* **Emergency vs. OPD Share (%):** How many patients arrive through Emergency compared to scheduled OPD visits.
* **Average Length of Stay (ALOS):** Average total days and ICU days per admission.
* **Mortality & DAMA Rates (%):** Share of patients ending in `EXPIRY` or leaving Against Medical Advice (`DAMA`).
* **Pollution Impact:** Daily Emergency admissions when city AQI crosses 200 (CPCB Poor category).

## 4. Questions Answered in This Analysis
1. How much longer do Emergency and Rural patients stay compared to OPD and Urban patients?
2. How does having 3 or more chronic conditions change ICU stay duration and survival rates?
3. Do spikes in Ludhiana's AQI and PM2.5 levels lead to higher daily Emergency cardiac visits?
4. Which months and days of the week see the highest hospital bed demand?
5. What lab values (Ejection Fraction and Creatinine) stand out in critical (`EXPIRY`) cases?
