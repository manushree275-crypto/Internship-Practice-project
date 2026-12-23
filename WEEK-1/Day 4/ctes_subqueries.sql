USE business_intelligence;

-- 1. CTE: running total of revenue by month
WITH monthly AS (
    SELECT DATE_FORMAT(order_date, '%Y-%m') AS order_month,
           ROUND(SUM(sales), 2) AS revenue
    FROM superstore_sales
    GROUP BY order_month
)
SELECT order_month,
       revenue,
       ROUND(SUM(revenue) OVER (ORDER BY order_month), 2) AS running_total
FROM monthly
ORDER BY order_month;

-- 2. CTE: year-over-year revenue comparison
WITH yearly AS (
    SELECT YEAR(order_date) AS order_year,
           ROUND(SUM(sales), 2) AS revenue
    FROM superstore_sales
    GROUP BY order_year
)
SELECT order_year,
       revenue,
       LAG(revenue) OVER (ORDER BY order_year) AS prev_year_revenue,
       ROUND((revenue - LAG(revenue) OVER (ORDER BY order_year))
             / LAG(revenue) OVER (ORDER BY order_year) * 100, 2) AS yoy_growth_pct
FROM yearly
ORDER BY order_year;

-- 3. Subquery: top product per region (by revenue)
SELECT t.region,
       t.product_name,
       ROUND(t.revenue, 2) AS revenue
FROM (
    SELECT region, product_name, SUM(sales) AS revenue
    FROM superstore_sales
    GROUP BY region, product_name
) t
JOIN (
    SELECT region, MAX(revenue) AS max_revenue
    FROM (
        SELECT region, product_name, SUM(sales) AS revenue
        FROM superstore_sales
        GROUP BY region, product_name
    ) r
    GROUP BY region
) m
  ON t.region = m.region
 AND t.revenue = m.max_revenue
ORDER BY t.region;

-- 4. Window function: RANK() by region revenue
WITH region_rev AS (
    SELECT region,
           ROUND(SUM(sales), 2) AS revenue
    FROM superstore_sales
    GROUP BY region
)
SELECT region,
       revenue,
       RANK() OVER (ORDER BY revenue DESC) AS revenue_rank
FROM region_rev
ORDER BY revenue_rank;