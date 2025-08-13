 #Function to calculate revenue
def calculate_revenue(price, quantity):
        
        return price * quantity


#Sample code to calculate total revenue
kiwi_price = 4.50
kiwi_sold = 100

kiwi_revenue = calculate_revenue(kiwi_price, kiwi_sold)

print("Kiwi Revenue:", kiwi_price * kiwi_sold)