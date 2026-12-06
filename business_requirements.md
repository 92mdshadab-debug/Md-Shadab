# Business Requirements & Metric Governance

## 1. Stakeholder Matrix
| Stakeholder Role | Operational Question | Decision Enabled |
| :--- | :--- | :--- |
| **Regional Operations Head** | Which dark stores exceed a 25% SLA breach threshold? | Reallocate dark-store pickers vs. third-party delivery riders. |
| **City Logistics Lead** | Are evening peak delays caused by rider dispatch wait or road transit? | Adjust rider zone incentives during 18:00–22:00 windows. |
| **Product / Promise Engine Team** | Is the 10-minute promise realistic beyond 2.5 km? | Calibrate dynamic ETA buffers by distance tier. |

## 2. Official Metric Definitions
* **Denominator Rule:** Only orders with `order_status = 'Delivered'` are evaluated for delivery SLA performance. Cancelled orders (`6.0%` of volume) are tracked separately under cancellation diagnostics.
* **On-Time Threshold:** `actual_delivery_minutes <= promised_delivery_minutes`.
* **Stage Targets:**
  * Dark-store picking & packing (`prep_time_minutes`): **≤ 3.5 minutes**
  * Rider dispatch & handoff (`rider_wait_minutes`): **≤ 2.5 minutes**
  * Last-mile transit (`travel_time_minutes`): **≤ 4.0 minutes** (for ≤ 2.5 km zone)
