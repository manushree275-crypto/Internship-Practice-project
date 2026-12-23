USE business_intelligence;

-- 1. INNER JOIN: sales with product details
SELECT s.order_id, s.order_date, s.region, s.product_id,
       p.product_name, p.category, p.sub_category,
       s.sales, s.quantity, s.profit
FROM superstore_sales s
INNER JOIN dim_product p
    ON s.product_id = p.product_id
LIMIT 10;

-- 2. LEFT JOIN: all regions with sales totals
SELECT r.region,
       COUNT(s.order_id) AS order_lines,
       ROUND(SUM(s.sales), 2) AS total_sales,
       ROUND(SUM(s.profit), 2) AS total_profit
FROM dim_region r
LEFT JOIN superstore_sales s
    ON r.region = s.region
GROUP BY r.region;

-- 3. Fan-out check: should equal 9994
SELECT COUNT(*) AS joined_rows
FROM superstore_sales s
INNER JOIN dim_product p
    ON s.product_id = p.product_id;