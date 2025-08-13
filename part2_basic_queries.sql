#all data
SELECT * FROM Sales;

#Total revenue
SELECT
    Product,
    SUM(Price * Quantity) AS TotalRevenue
FROM
    Sales
GROUP BY
    Product;
   
#Highest Price
SELECT 
    Product, Price 
FROM
     Sales 
ORDER BY
     Price DESC
 LIMIT 1;

#A specific date
SELECT * FROM Sales
 WHERE
     OrderDate = '2025-04-07';