-- Display all records
SELECT * FROM sales;

-- Display customer names
SELECT customer_name FROM sales;

-- Find Electronics products
SELECT * FROM sales
WHERE category = 'Electronics';

-- Find products with price above 1000
SELECT * FROM sales
WHERE price > 1000;

-- Sort products by price
SELECT * FROM sales
ORDER BY price DESC;

-- Count total sales records
SELECT COUNT(*) FROM sales;