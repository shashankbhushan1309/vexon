-- SQL Analysis for Vexon Customer Sales Data

-- 1. Top 5 products by revenue
SELECT Product, Category, ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM sales_data
GROUP BY Product, Category
ORDER BY Total_Revenue DESC
LIMIT 5;

-- 2. Monthly sales trends
SELECT strftime('%Y-%m', Order_Date) AS Month, ROUND(SUM(Revenue), 2) AS Monthly_Revenue, COUNT(Order_ID) as Total_Orders
FROM sales_data
GROUP BY Month
ORDER BY Month ASC;

-- 3. Top customers
SELECT Customer_ID, ROUND(SUM(Revenue), 2) AS Total_Spent, COUNT(Order_ID) AS Total_Orders
FROM sales_data
GROUP BY Customer_ID
ORDER BY Total_Spent DESC
LIMIT 10;

-- 4. Region-wise performance
SELECT Region, ROUND(SUM(Revenue), 2) AS Total_Revenue, SUM(Quantity) AS Total_Items_Sold
FROM sales_data
GROUP BY Region
ORDER BY Total_Revenue DESC;
