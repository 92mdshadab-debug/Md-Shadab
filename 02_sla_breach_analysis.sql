-- 02_sla_breach_analysis.sql
-- Purpose: Evaluate SLA Breach Rates and Average Delay Minutes across cities, dark stores, and hour bands.

WITH delivered_orders AS (
    SELECT
        order_id,
        order_date,
        CAST(SUBSTR(order_time, 1, 2) AS INTEGER) AS order_hour,
        dark_store_id,
        city,
        product_category,
        promised_delivery_minutes,
        actual_delivery_minutes,
        CASE
            WHEN actual_delivery_minutes > promised_delivery_minutes
            THEN actual_delivery_minutes - promised_delivery_minutes
            ELSE 0
        END AS delay_minutes,
        CASE
            WHEN actual_delivery_minutes > promised_delivery_minutes THEN 1
            ELSE 0
        END AS is_breached
    FROM cleaned_blinkit_orders
    WHERE order_status = 'Delivered'
)
SELECT
    city,
    dark_store_id,
    COUNT(*) AS delivered_count,
    SUM(is_breached) AS breached_count,
    ROUND(100.0 * SUM(is_breached) / COUNT(*), 2) AS sla_breach_rate_pct,
    ROUND(AVG(CASE WHEN is_breached = 1 THEN delay_minutes END), 2) AS avg_delay_when_breached
FROM delivered_orders
GROUP BY city, dark_store_id
ORDER BY sla_breach_rate_pct DESC;
