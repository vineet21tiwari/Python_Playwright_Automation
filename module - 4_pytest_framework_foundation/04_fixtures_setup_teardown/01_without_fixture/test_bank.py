import pytest


class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        self.balance -= amount

# account = BankAccount(1000)


@pytest.fixture
def account():
    print("\nCreating a new bank account")
    return BankAccount(1000)

def test_initial_balance(account):
    # account = BankAccount(1000)

    assert account.balance == 1000

def test_deposit(account):
    # account = BankAccount(1000)
    account.deposit(500)
    assert account.balance == 1500

def test_withdraw(account):
    # account = BankAccount(1000)
    account.withdraw(500)
    assert account.balance == 500