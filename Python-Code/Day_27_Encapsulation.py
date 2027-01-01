
# Day 27: Encapsulation in Python

class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance  # Private attribute

    # Getter method
    def get_balance(self):
        return self.__balance

    # Method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount!")

    # Method to withdraw money
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn successfully!")
        else:
            print("Insufficient balance or invalid amount!")


# Creating an object
account = BankAccount("Vaishnavi", 5000)

print("Account Holder:", account.account_holder)
print("Initial Balance:", account.get_balance())

account.deposit(2000)
account.withdraw(1000)

print("Final Balance:", account.get_balance())
