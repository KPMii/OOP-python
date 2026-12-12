# What you're building
# A simple banking system where users can:
# - Create a bank account.
# - Check their balance.
# - Deposit money.
# - Withdraw money.
# - Display account information.

class BankAccount():
    def __init__(self, name, balance, job_occupation):
        self.name = name
        self.balance = balance
        self.job_occupation = job_occupation

    def Balance(self):
        print(f"Total balance: ${self.balance}")

    def Deposit(self, amount):
        newAmount = amount + self.balance
        print(f"Deposited ${amount}")
        print(f"Total: ${newAmount}")

person = BankAccount("Kitz", 1500, True)

person.Deposit(500)