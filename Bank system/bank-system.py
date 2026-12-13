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
        self.balance += amount
        print(f"Deposited ${amount}")

    def Withdraw(self, amount):
        if amount > self.balance:
            return print("Insufficient amount to withdraw balanace amount")
        else:
            self.balance -= amount

    def Info(self):
        print(f"Name: {self.name}, Balance: {self.balance}, Employed: {self.job_occupation}")

accounts = {"1021" : BankAccount("Kitz", 1500, True),
            "1210" : BankAccount("Dani", 2500, True),
            "5319" : BankAccount("Kitz", 1500, True)
            }

while True:
    print("Welcome, Dear Customer!")
    print("1: Login")
    print("2: Exit")
    choice = input("Enter: ")

    if choice == "1":

        accountNumber = input("Enter Account number: ")
        
        if accountNumber in accounts:
            current_account = accounts[accountNumber]
        
            print(f"Welcome {current_account.name}")

            while True:
                print("Select option:")
                print("1: Deposit")
                print("2: Withdraw")
                print("3: Balance")
                print("4: Log out")
                print(" ")

                choice = input("Enter: ")

                if choice == "1":
                    amount = float(input("Enter amount: "))
                    current_account.Deposit(amount)

                elif choice == "2":
                    amount = float(input("Enter amount: "))
                    current_account.Withdraw(amount)

                elif choice == "3":
                    current_account.Balance()

                elif choice == "4":
                    break

                else: 
                    print("Invalid input")        

    elif choice == "2":
        print("Thank you and come again!")
        break
    else:
        print("Invalid input")

    
        
