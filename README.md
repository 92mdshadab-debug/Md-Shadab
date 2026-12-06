# Blinkit Quick-Commerce Delivery SLA & Bottleneck Diagnostic

## Executive Summary
Quick-commerce platforms rely on a strict **10-to-15-minute delivery promise** to retain high-frequency urban customers. Rather than evaluating high-level city averages, this project analyzes **6,000 simulated orders across 12 dark stores over a 4-week operational cycle** to pinpoint *where* SLA breaches occur and *which operational stage* causes them—**store picking/prep**, **rider dispatch wait**, or **last-mile transit**.

> **Disclaimer:** This project uses a synthetic dataset simulated to mirror real-world quick-commerce logistics and does not represent proprietary Blinkit data.

---

## Business Problem & Objectives
Regional Operations Managers face rising late deliveries during peak evening and weekend windows. Adding delivery partners blindly increases fleet cost without fixing in-store picking bottlenecks. This analysis answers three operational questions:
1. **Where are SLAs failing?** Which specific `dark_store_id` locations and `product_category` segments show the highest breach rates?
2. **When do bottlenecks peak?** Which day-of-week and operating-hour windows experience cascading delays?
3. **What is the root cause?** Are delays driven by **in-store preparation (`prep_time_minutes`)**, **rider handoff lag (`rider_wait_minutes`)**, or **last-mile distance (`travel_time_minutes`)**?

---

## Core KPI Definitions
* **SLA Breach Rate (%):** Percentage of completed orders where `actual_delivery_minutes > promised_delivery_minutes` (cancelled orders excluded).
* **Delay Minutes:** $\max(0,\ \text{actual\_delivery\_minutes} - \text{promised\_delivery\_minutes})$
* **In-Store Bottleneck Share (%):** Proportion of delayed orders where `prep_time_minutes` exceeds the 3.5-minute dark-store target.

---

## Repository Structure
```text
blinkit-quick-commerce-sla-root-cause/
├── README.md
├── .gitignore
├── docs/
│   ├── business_requirements.md       # Stakeholder matrix, KPI definitions, scope
│   └── executive_summary_memo.md      # 1-page operational recommendations for Ops Head
├── data/
│   ├── raw_blinkit_orders.csv         # 6,012 simulated orders (with intentional dirty data for cleaning showcase)
│   └── cleaned_blinkit_orders.csv     # Post-Excel/Python cleaned dataset (6,000 orders)
├── scripts/
│   ├── simulate_orders.py             # Generates 12 dark stores, 4 weeks, realistic delay distributions
│   ├── 01_data_audit_cleaning.sql     # Null/duplicate checks, standardization
│   ├── 02_sla_breach_analysis.sql     # City, dark-store, and hour-band breach rates
│   └── 03_bottleneck_attribution.sql  # Isolates prep vs. rider wait vs. distance delays
├── excel/
│   └── Blinkit_Delivery_Performance_Analysis.xlsx  # Executive Dashboard, Formulas, Conditional Formatting & Chart
└── visuals/
    └── .gitkeep
```

---

## Tech Stack & Workflow
1. **Python (`scripts/simulate_orders.py`):** Generated 6,000 realistic order records across 12 dark stores (Delhi NCR, Hyderabad, Pune) with controlled anomalies (whitespace padding, duplicate IDs, casing issues) to replicate raw operational exports.
2. **Microsoft Excel (`excel/Blinkit_Delivery_Performance_Analysis.xlsx`):**
   * Executed data quality audits (`COUNTBLANK`, `COUNTIF` duplicate flags) and standardized text fields (`TRIM`, `PROPER`).
   * Engineered `Delay_Minutes` (`=MAX(0, I2-H2)`), `SLA_Status`, and `Primary_Delay_Driver` columns, alongside a dynamic **Executive Dashboard** tab with conditional formatting and store-level breach charts.
3. **SQL (`scripts/01_data_audit_cleaning.sql` – `03_bottleneck_attribution.sql`):** Queried store-level breach rates, peak-hour cohorts, and stage-wise delay attribution using CTEs and conditional aggregations.

---

## Key Operational Recommendations
* **Dark-Store Picker Reallocation:** Stores exceeding a 3.5-minute average `prep_time_minutes` (`DS-DEL-02`, `DS-HYD-03`, `DS-PUN-01`) during 18:00–22:00 require dedicated evening pickers rather than additional riders.
* **Dynamic Promise Buffer:** Temporarily widen `promised_delivery_minutes` by +3 minutes on high-distance orders (`distance_km > 3.2`) during peak traffic bands to protect customer trust.
