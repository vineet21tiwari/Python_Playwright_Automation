# without encapsulation
# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance

# with encapsulation
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, balance):
        self.__balance = balance

account = BankAccount("John",10000)
account.balance = -50000
print(account.name)
print(account._BankAccount__balance)
print("public balance" , account.balance)
print("private balance" , account.get_balance())