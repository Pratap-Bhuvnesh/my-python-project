class Atm:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance
    
atm = Atm(1000)
try:
    print("Current balance:", atm.balance)
    atm.withdraw(1500)  
except ValueError as e:
    print("Error:", e)

try:
    atm.deposit(-500)
except ValueError as e:
    print("Error:", e)

print("Final balance:", atm.balance)