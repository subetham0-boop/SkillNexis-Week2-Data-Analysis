
-- 1. Count total records
SELECT COUNT(*) AS total_sales
FROM sales;

-- 2. Calculate total quantity sold
SELECT SUM(quantity) AS total_quantity
FROM sales;

-- 3. Calculate average product price
SELECT AVG(price) AS average_price
FROM sales;

-- 4. Find highest product price
SELECT MAX(price) AS highest_price
FROM sales;

-- 5. Find lowest product price
SELECT MIN(price) AS lowest_price
FROM sales;

-- 6. Calculate total revenue
SELECT SUM(quantity * price) AS total_revenue
FROM sales;
