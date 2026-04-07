-- Total Sales
SELECT SUM(Sales) AS total_sales FROM orders;

-- Sales by Region
SELECT Region, SUM(Sales) AS total_sales
FROM orders
GROUP BY Region;

-- Profit by Category
SELECT Category, SUM(Profit) AS total_profit
FROM orders
GROUP BY Category;

-- Top 5 Products
SELECT Product_Name, SUM(Sales) AS sales
FROM orders
GROUP BY Product_Name
ORDER BY sales DESC
LIMIT 5;

-- Monthly Sales
SELECT MONTH(Order_Date) AS month, SUM(Sales) AS total_sales
FROM orders
GROUP BY month
ORDER BY month;