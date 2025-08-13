fruits = {
    'apple': 2.99,
    'banana': 1.37,
    'orange': 3.79,
    'grape': 1.20
}


units_sold = {
    'apple': 150,
    'banana': 200,
    'orange': 100,
    'grape': 50
}

total_revenue = 0.0



#Calculating revenue for each fruit and sum up
for fruit_name, price_per_unit in fruits.items():
    sold_quantity = units_sold.get(fruit_name, 0)
    current_fruit_revenue = price_per_unit * sold_quantity
    
    total_revenue += current_fruit_revenue
    # Accumulates the total revenue
total_revenue += current_fruit_revenue
print(f"{fruit_name.capitalize()}: ${current_fruit_revenue:.2f} (Units sold: {sold_quantity})\n")

print("Total Revenue: ${:.2f}".format(total_revenue))
