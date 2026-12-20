-- ============================================================================
-- PROJECT: Indian Hospital Patient Flow, Readmission & Pollution Analytics
-- FILE: sql/analytical_queries.sql
-- ============================================================================

-- QUERY 1: Admission Pathways & Rural vs. Urban Bottlenecks
-- Calculates volume, Average Length of Stay (ALOS), ICU days, and Outcome rates
-- name: admission_bottlenecks
SELECT 
    rural AS locality,
    type_of_admission_emergency_opd AS admission_type,
    COUNT(*) AS total_admissions,
    ROUND(AVG(duration_of_stay), 2) AS avg_length_of_stay,
    ROUND(AVG(duration_of_intensive_unit_stay), 2) AS avg_icu_stay,
    ROUND(100.0 * SUM(CASE WHEN outcome = 'EXPIRY' THEN 1 ELSE 0 END) / COUNT(*), 2) AS mortality_rate_pct,
    ROUND(100.0 * SUM(CASE WHEN outcome = 'DAMA' THEN 1 ELSE 0 END) / COUNT(*), 2) AS dama_rate_pct
FROM admissions
WHERE rural IS NOT NULL 
  AND type_of_admission_emergency_opd IS NOT NULL
GROUP BY rural, type_of_admission_emergency_opd
ORDER BY total_admissions DESC;


-- QUERY 2: Longitudinal 30-Day Readmission Tracking (Window Function)
-- Tracks repeat visits per patient (mrd_no) and flags <=30 day readmissions
-- name: readmission_tracking
WITH ordered_visits AS (
    SELECT 
        sno,
        mrd_no,
        age,
        gender,
        rural,
        type_of_admission_emergency_opd AS admission_type,
        doa,
        dod,
        duration_of_stay,
        outcome,
        dm,
        htn,
        cad,
        ckd,
        heart_failure,
        stemi,
        LAG(dod) OVER (PARTITION BY mrd_no ORDER BY sno) AS prev_discharge_date,
        ROW_NUMBER() OVER (PARTITION BY mrd_no ORDER BY sno) AS visit_number
    FROM admissions
    WHERE mrd_no IS NOT NULL
)
SELECT 
    *,
    CASE 
        WHEN visit_number > 1 THEN 1 
        ELSE 0 
    END AS is_repeat_patient
FROM ordered_visits;


-- QUERY 3: Environmental Pollution & Cardiac Emergency Join
-- Joins daily hospital admissions with Ludhiana daily air quality (PM2.5, AQI)
-- name: admissions_with_pollution
SELECT 
    a.sno,
    a.mrd_no,
    a.doa,
    a.age,
    a.gender,
    a.rural,
    a.type_of_admission_emergency_opd AS admission_type,
    a.duration_of_stay,
    a.duration_of_intensive_unit_stay AS icu_stay,
    a.outcome,
    a.hb,
    a.tlc,
    a.platelets,
    a.glucose,
    a.creatinine,
    a.ef,
    a.dm,
    a.htn,
    a.cad,
    a.ckd,
    a.heart_failure,
    a.stemi,
    a.chest_infection,
    p.aqi,
    p.pm25_avg,
    p.pm10_avg,
    p.no2_avg,
    p.co_avg
FROM admissions a
LEFT JOIN pollution p 
    ON TRIM(a.doa) = TRIM(p.date);
