class ATM:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        
    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Transaction Denied: Insufficient funds for {self.owner}.")
        else:
            self.balance -= amount 
            print(f"Withdrew ₱{amount}. New Balance: ₱{self.balance}")

# --- Testing ---
my_atm = ATM("Cainta User", 10000)

my_atm.withdraw(500)   # Should print: New Balance: 9500
my_atm.withdraw(20000) # Should print: Transaction Denied