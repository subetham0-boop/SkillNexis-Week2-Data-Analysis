
-- 1. Total revenue by category
SELECT category,
       SUM(quantity * price) AS total_revenue
FROM sales
GROUP BY category;

-- 2. Count products in each category
SELECT category,
       COUNT(*) AS total_products
FROM sales
GROUP BY category;

-- 3. Average price by category
SELECT category,
       AVG(price) AS average_price
FROM sales
GROUP BY category;
