class BankAccount: #CLASS
    def __init__(self, account_number, owner_name, balance): #ATTRIBUTES
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

    def deposit(self, amount):  #ATTRIBUTES
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):    #ATTRIBUTES
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance")

    def check_balance(self):  #ATTRIBUTES
        print(f"Current balance: {self.balance}")


# Object creation
account = BankAccount(101, "Alex", 5000)

# Method calls
account.deposit(20000)
account.withdraw(1000)
account.check_balance()