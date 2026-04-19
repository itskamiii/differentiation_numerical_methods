class Hero:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
    def take_damage(self, damage_amount):
        self.hp -= damage_amount
        print(f"{self.name} took {damage_amount} damage! HP is now {self.hp}")
    def attack(self, enemy):
        print(f"{self.name} attacks {enemy.name}!")
        enemy.take_damage(10)

hero1 = Hero("Goku", 100)
hero2 = Hero("Vegeta", 100)

hero1.attack(hero2)