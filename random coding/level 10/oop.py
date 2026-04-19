class BankAccount:
    def __init__(self, owner_name, start_balance):
        self.owner = owner_name
        self.balance = start_balance
        
    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner}'s New balance is: ₱{self.balance}")
    
account1 = BankAccount("Mario", 1000)
account2 = BankAccount("Luigi", 500)

account1.deposit(250)