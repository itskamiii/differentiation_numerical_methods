shop_name = "Cainta Customs"
print(shop_name)

mechanic_name = "Jandell"
hourly_rate = 500

name = input("Who is the Mechanic?: ")
rate = float(input("What is the rate?: "))

shop_is_open = True
is_holiday = False
if shop_is_open and not is_holiday:
    print("Welcome to Cainta Customs!")
else:
    print("Sorry, we're closed.")

inventory = {"Oil":350, "Tire":1500, "Battery":1200}
print(inventory['Tire'])

services = ["Change Oil", "Vulcanizing", "Alignment"]
for service in services:
    print(service)
    
inventory = {"Oil":350, "Tire":1500, "Battery":1200}
for item in inventory:
    total = 0
    price = inventory[item]
    total += price

print(total)

inventory = {"Oil":350, "Tire":1500, "Battery":1200}
def calculate_total(inventory):
    total = 0
    for item in inventory:
        price = inventory[item]
        total += price
    return total    

total_price = calculate_total(inventory)
print(total_price)

class Part:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    def show_info(self):
        print(f"{self.name} costs {self.price}")
        
item1 = Part("Oil", 350) #instantiation
item2 = Part("Brake Pads", 800)
item2.show_info()
print(f"{item1.name} costs {item1.price}")