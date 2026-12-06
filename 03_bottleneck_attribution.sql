-- 03_bottleneck_attribution.sql
-- Purpose: Decompose SLA breaches into In-Store Prep, Rider Dispatch Wait, and Last-Mile Transit delays.

WITH breached_orders AS (
    SELECT
        dark_store_id,
        city,
        CASE
            WHEN CAST(SUBSTR(order_time, 1, 2) AS INTEGER) BETWEEN 18 AND 22 THEN 'Evening Peak (18-22)'
            WHEN CAST(SUBSTR(order_time, 1, 2) AS INTEGER) BETWEEN 8 AND 10 THEN 'Morning Peak (08-10)'
            ELSE 'Off-Peak'
        END AS daypart,
        prep_time_minutes,
        rider_wait_minutes,
        travel_time_minutes,
        (actual_delivery_minutes - promised_delivery_minutes) AS delay_minutes
    FROM cleaned_blinkit_orders
    WHERE order_status = 'Delivered'
      AND actual_delivery_minutes > promised_delivery_minutes
)
SELECT
    dark_store_id,
    city,
    daypart,
    COUNT(*) AS breached_orders,
    ROUND(AVG(prep_time_minutes), 2) AS avg_prep_mins,
    ROUND(AVG(rider_wait_minutes), 2) AS avg_rider_wait_mins,
    ROUND(AVG(travel_time_minutes), 2) AS avg_travel_mins,
    ROUND(100.0 * SUM(CASE WHEN prep_time_minutes > 3.5 THEN 1 ELSE 0 END) / COUNT(*), 1) AS in_store_bottleneck_pct
FROM breached_orders
GROUP BY dark_store_id, city, daypart
ORDER BY breached_orders DESC;
