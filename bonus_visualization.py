import sqlite3
import matplotlib.pyplot as plt

try:

    connection = sqlite3.connect("my_database.db")
    cursor = connection.cursor()
    print("Successfully connected to the database.")
except sqlite3.Error as e:
    print(f"Error connecting to database: {e}")
    exit()


query = """
SELECT
    Product,
    SUM(Price * Quantity) AS TotalRevenue
FROM
    Sales
GROUP BY
    Product
ORDER BY
    TotalRevenue DESC;
"""

cursor.execute(query)
data = cursor.fetchall()
connection.close()

# Prepare data for visualization
plt.figure(figsize=(8, 6))
products = [row[0] for row in data]
revenues = [row[1] for row in data]

# Create bar chart
plt.bar(products, revenues, color="skyblue")
plt.xlabel("Products")
plt.ylabel("Total Revenue")
plt.title("Total Revenue by Product")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("revenue_chart.png")
plt.show()  
