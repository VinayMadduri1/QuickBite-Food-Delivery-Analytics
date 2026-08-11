/* QuickBite: 15 beginner-friendly SQL Server business questions */

USE QuickBiteAnalytics;
GO

-- Revenue in this project = order value - discount + delivery fee.
-- Only delivered orders are counted as revenue.

-- 1. Total number of orders: counts every order, including cancelled ones.
SELECT COUNT(*) AS total_orders
FROM orders;

-- 2. Total revenue: adds the net amount from delivered orders only.
SELECT SUM(order_value - discount + delivery_fee) AS total_revenue
FROM orders
WHERE order_status = 'Delivered';

-- 3. Average order value: average food value before discount and delivery fee.
SELECT AVG(order_value) AS average_order_value
FROM orders;

-- 4. Orders by city: JOIN orders with customers because city is in customers.
SELECT c.city, COUNT(o.order_id) AS total_orders
FROM orders AS o
JOIN customers AS c ON o.customer_id = c.customer_id
GROUP BY c.city
ORDER BY total_orders DESC;

-- 5. Revenue by food category: compares category-level delivered revenue.
SELECT food_category,
       SUM(order_value - discount + delivery_fee) AS total_revenue
FROM orders
WHERE order_status = 'Delivered'
GROUP BY food_category
ORDER BY total_revenue DESC;

-- 6. Top 10 restaurants by revenue: joins restaurant names to delivered orders.
SELECT TOP 10 r.restaurant_name,
       SUM(o.order_value - o.discount + o.delivery_fee) AS total_revenue
FROM orders AS o
JOIN restaurants AS r ON o.restaurant_id = r.restaurant_id
WHERE o.order_status = 'Delivered'
GROUP BY r.restaurant_name
ORDER BY total_revenue DESC;

-- 7. Most-used payment method: the first row is the most common method.
SELECT TOP 1 payment_method, COUNT(*) AS order_count
FROM orders
GROUP BY payment_method
ORDER BY order_count DESC;

-- 8. Monthly revenue: CONVERT changes the order date to YYYY-MM for easy grouping.
SELECT CONVERT(CHAR(7), order_date, 120) AS order_month,
       SUM(order_value - discount + delivery_fee) AS total_revenue
FROM orders
WHERE order_status = 'Delivered'
GROUP BY CONVERT(CHAR(7), order_date, 120)
ORDER BY order_month;

-- 9. Cancellation rate: CASE WHEN counts cancelled orders inside all orders.
SELECT CAST(
       100.0 * SUM(CASE WHEN order_status = 'Cancelled' THEN 1 ELSE 0 END) / COUNT(*)
       AS DECIMAL(5, 2)
       ) AS cancellation_rate_percent
FROM orders;

-- 10. Average delivery time by city: NULL delivery times for cancelled orders are ignored by AVG.
SELECT c.city,
       AVG(CAST(o.delivery_time_minutes AS DECIMAL(10, 2))) AS average_delivery_time_minutes
FROM orders AS o
JOIN customers AS c ON o.customer_id = c.customer_id
WHERE o.order_status = 'Delivered'
GROUP BY c.city
ORDER BY average_delivery_time_minutes;

-- 11. Top 10 customers by spending: a CTE first calculates each customer's total spend.
WITH customer_spending AS (
    SELECT o.customer_id,
           SUM(o.order_value - o.discount + o.delivery_fee) AS total_spending
    FROM orders AS o
    WHERE o.order_status = 'Delivered'
    GROUP BY o.customer_id
)
SELECT TOP 10 c.customer_id, c.city, cs.total_spending
FROM customer_spending AS cs
JOIN customers AS c ON cs.customer_id = c.customer_id
ORDER BY cs.total_spending DESC;

-- 12. Highest-rated restaurants: lists the restaurants with the best listed rating.
SELECT TOP 10 restaurant_name, city, cuisine, restaurant_rating
FROM restaurants
ORDER BY restaurant_rating DESC, restaurant_name;

-- 13. Average customer rating: cancelled orders have NULL ratings and are ignored.
SELECT AVG(CAST(customer_rating AS DECIMAL(10, 2))) AS average_customer_rating
FROM orders
WHERE order_status = 'Delivered';

-- 14. Weekday vs weekend orders: CASE WHEN labels Saturday and Sunday as Weekend.
-- 1900-01-01 was a Monday, so this calculation does not depend on SQL Server DATEFIRST settings.
SELECT CASE
           WHEN DATEDIFF(DAY, '19000101', order_date) % 7 IN (5, 6) THEN 'Weekend'
           ELSE 'Weekday'
       END AS day_type,
       COUNT(*) AS total_orders
FROM orders
GROUP BY CASE
             WHEN DATEDIFF(DAY, '19000101', order_date) % 7 IN (5, 6) THEN 'Weekend'
             ELSE 'Weekday'
         END
ORDER BY total_orders DESC;

-- 15. Top 5 restaurants in each city: ROW_NUMBER is a window function.
-- It ranks each restaurant by revenue within its own city.
WITH restaurant_revenue AS (
    SELECT r.city,
           r.restaurant_name,
           SUM(o.order_value - o.discount + o.delivery_fee) AS total_revenue
    FROM orders AS o
    JOIN restaurants AS r ON o.restaurant_id = r.restaurant_id
    WHERE o.order_status = 'Delivered'
    GROUP BY r.city, r.restaurant_name
), ranked_restaurants AS (
    SELECT city,
           restaurant_name,
           total_revenue,
           ROW_NUMBER() OVER (PARTITION BY city ORDER BY total_revenue DESC) AS restaurant_rank
    FROM restaurant_revenue
)
SELECT city, restaurant_rank, restaurant_name, total_revenue
FROM ranked_restaurants
WHERE restaurant_rank <= 5
ORDER BY city, restaurant_rank;
