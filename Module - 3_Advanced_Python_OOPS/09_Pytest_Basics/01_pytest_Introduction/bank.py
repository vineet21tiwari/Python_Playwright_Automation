def deposit(balance, amount):
    return balance + amount


def withdraw(balance, amount):

    if amount <= balance:
        return balance - amount
    else:
        return balance


def is_valid_pin(pin):

    if isinstance(pin, str) and len(pin) == 4 and pin.isdigit():
        return True
    else:
        return False


def check_balance(balance):
    return balance