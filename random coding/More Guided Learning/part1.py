print("Welcome to the Shop!")

shop_name = "Jandell's Moto Shop"
engine_cc = 155

print(type(engine_cc))

inventory = []

class Part:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        
inventory.append(Part("Oil", 350))
inventory.append(Part("Tires", 1500))
inventory.append(Part("Battery", 1200))
print(Part)