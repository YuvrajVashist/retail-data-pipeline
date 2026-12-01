-- 1. Total revenue
SELECT ROUND(SUM(sales_amount), 2) AS total_revenue
FROM orders;

-- 2. Revenue by product
SELECT product, SUM(sales_amount) AS revenue
FROM orders
GROUP BY product
ORDER BY revenue DESC;

-- 3. Monthly revenue
SELECT substr(order_date, 1, 7) AS month,
       ROUND(SUM(sales_amount), 2) AS monthly_revenue
FROM orders
GROUP BY month
ORDER BY month;

-- 4. Top 10 customers by revenue
SELECT customer_id, ROUND(SUM(sales_amount), 2) AS revenue
FROM orders
GROUP BY customer_id
ORDER BY revenue DESC
LIMIT 10;

-- 5. Revenue by category
SELECT category, ROUND(SUM(sales_amount), 2) AS revenue
FROM orders
GROUP BY category
ORDER BY revenue DESC;

-- 6. Order volume by day
SELECT order_date, COUNT(*) AS order_count
FROM orders
GROUP BY order_date
ORDER BY order_date;
