class BankAccount:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance: ${self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0:
            if self.balance >= amount:
                self.balance -= amount
                print(f"Withdrew ${amount}. New balance: ${self.balance}")
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")

    def get_balance(self):
        return self.balance
    
    def get_account_info(self):
        return f"Account holder: {self.name}, Account number: {self.account_number}, Balance: ${self.balance}"

account = BankAccount("Alice", "123456789")
print(account.get_account_info())   
account.deposit(1000)
account.withdraw(200)
print(f"Current balance: ${account.get_balance()}") 
account.withdraw(900)
print(f"Current balance: ${account.get_balance()}") 