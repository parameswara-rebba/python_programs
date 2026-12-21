# Lesson: Methods
# Run it from the repo root:  python 2_intermediate/06_oop/lessons/03_methods.py

"""Methods are functions inside a class. They get the object as their first parameter, self."""


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            print("  Not enough money!")
            return self.balance
        self.balance -= amount
        return self.balance

    def describe(self):
        return f"{self.owner} has {self.balance}"


acct = BankAccount("Ada", 100)
acct.deposit(50)                # Python passes acct as self automatically
acct.withdraw(500)
acct.withdraw(30)
print(acct.describe())
print(BankAccount.describe(acct))   # the same call, written the long way
