class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if self.amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if amount > 0 and amount < self.__balance:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance