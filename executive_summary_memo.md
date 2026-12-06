# Executive Summary Memo: Quick-Commerce SLA Bottleneck Diagnostic

**To:** Regional Operations Leadership  
**Subject:** Root-Cause Decomposition of Peak-Hour Delivery Delays (4-Week Review)  

---

## 1. Headline Findings
Across **5,640 completed orders** (out of 6,000 total orders across 12 dark stores in Delhi NCR, Hyderabad, and Pune), overall SLA breaches cluster heavily inside specific dark stores and evening peak windows (`18:00–22:00`) rather than occurring uniformly across the network.

* **In-Store Bottleneck Stores (`DS-DEL-02`, `DS-HYD-03`, `DS-PUN-01`):** Over 60% of breached orders at these locations exceeded the 3.5-minute picking target before a rider ever departed the store.
* **Dispatch Handoff Lag (`DS-DEL-04`, `DS-HYD-03`):** Elevated `rider_wait_minutes` during 19:00–21:00 indicates rider supply shortages at store pickup bays.

## 2. Recommended Action Plan
1. **Shift Picker Headcount (Immediate):** Reassign 2 cross-trained store associates to dedicated order picking between 18:00 and 22:00 at `DS-DEL-02`, `DS-HYD-03`, and `DS-PUN-01`.
2. **Pre-Position Riders at High-Wait Stores:** Introduce peak-hour surge incentives for riders stationed within 1 km of `DS-DEL-04` and `DS-HYD-03`.
3. **Audit Raw Export Pipelines:** Enforce automated `TRIM()` and primary-key deduplication rules on daily POS/WMS CSV extracts prior to BI ingestion.
