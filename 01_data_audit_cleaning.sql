-- 01_data_audit_cleaning.sql
-- Purpose: Inspect raw quick-commerce order exports for duplicates, whitespace anomalies, and missing timestamps.

-- 1. Check total rows vs distinct order_ids
SELECT
    COUNT(*) AS total_raw_rows,
    COUNT(DISTINCT order_id) AS unique_orders,
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_rows
FROM raw_blinkit_orders;

-- 2. Detect whitespace or casing inconsistencies in product_category
SELECT
    product_category AS raw_category,
    TRIM(product_category) AS standardized_category,
    COUNT(*) AS affected_rows
FROM raw_blinkit_orders
WHERE product_category <> TRIM(product_category)
   OR product_category = LOWER(product_category)
GROUP BY 1, 2;

-- 3. Verify cancelled orders have NULL delivery stage timestamps
SELECT
    order_status,
    COUNT(*) AS total_orders,
    SUM(CASE WHEN actual_delivery_minutes IS NULL THEN 1 ELSE 0 END) AS null_actual_mins
FROM cleaned_blinkit_orders
GROUP BY order_status;
