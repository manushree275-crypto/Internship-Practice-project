USE business_intelligence;

-- 1. Total revenue by region
SELECT region,
       ROUND(SUM(sales), 2) AS total_revenue
FROM superstore_sales
GROUP BY region
ORDER BY total_revenue DESC;

-- 2. Top 10 products by sales quantity
SELECT product_id,
       product_name,
       SUM(quantity) AS total_quantity
FROM superstore_sales
GROUP BY product_id, product_name
ORDER BY total_quantity DESC
LIMIT 10;

-- 3. Low-revenue segments (HAVING)
SELECT region,
       segment,
       ROUND(SUM(sales), 2) AS total_revenue
FROM superstore_sales
GROUP BY region, segment
HAVING SUM(sales) < 150000
ORDER BY total_revenue ASC;

-- Check order_date data type
SHOW COLUMNS FROM superstore_sales LIKE 'order_date';



-- 4. Monthly revenue MoM 
WITH monthly AS (
    SELECT DATE_FORMAT(order_date, '%Y-%m') AS order_month,
           ROUND(SUM(sales), 2) AS revenue
    FROM superstore_sales
    GROUP BY order_month
)
SELECT order_month,
       revenue,
       LAG(revenue) OVER (ORDER BY order_month) AS prev_month_revenue,
       ROUND((revenue - LAG(revenue) OVER (ORDER BY order_month))
             / LAG(revenue) OVER (ORDER BY order_month) * 100, 2) AS mom_growth_pct
FROM monthly
ORDER BY order_month;