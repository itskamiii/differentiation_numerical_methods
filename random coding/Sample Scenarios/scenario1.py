gas_type = input("Enter Gas Type (Regular, Premium, or Diesel):")
gas_liters = float(input("Enter number of liters: "))

gas_prices = {"Regular":65.00, "Premium":72.00, "Diesel":58.00}

while True:
    try:
        customer_total_gas = gas_prices[gas_type] * gas_liters
        if customer_total_gas > 500:
            customer_total_gas = customer_total_gas * 0.05
        break
    except ValueError:
        print("Error Unknown Fuel.")
        
print(f"Total Gas Price: ₱{customer_total_gas}")