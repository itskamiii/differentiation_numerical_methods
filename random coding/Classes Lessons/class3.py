class Person:
    def __init__ (self, name, money):
        self.name = name
        self.money = money
        
    def give_money(self, amount, friend):
        if self.money >= amount:
            self.money -= amount
            friend.money += amount
            print(f"{self.name} gave ₱{amount} to {friend.name}.")
        else:
            print("Not enough balance")
            
p1 = Person("Jandell", 1000)
p2 = Person("Tomi", 500)

p1.give_money(200, p2)
print(f"{p1.name}'s Money: ₱{p1.money}")