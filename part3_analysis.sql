# Total Revenue from all Products
SELECT SUM(Price * Quantity) AS TotalRevenue
FROM Sales;

#Most popular Product
SELECT Product  FROM Sales
ORDER BY Quantity DESC
LIMIT 1;

# Average Order Value
SELECT AVG(Price * Quantity) AS AverageOrderValue
FROM Sales;

# Total number of Unique Products
SELECT COUNT(DISTINCT Product) AS UniqueProducts 
FROM Sales;

#Products of the Highest Revenue
     SELECT
    Product,
    SUM(Price * Quantity) AS TotalRevenue
FROM
    Sales
GROUP BY
    Product
ORDER BY
    TotalRevenue DESC
LIMIT 1;