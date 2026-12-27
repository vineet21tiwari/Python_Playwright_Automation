# from bank import deposit, withdraw, is_valid_pin, check_balance
from bank import deposit
from bank import withdraw
from bank import is_valid_pin
from bank import check_balance

def test_deposit():
    actual_result = deposit(3000,2000)
    expected_result = 5000
    assert actual_result == expected_result

def test_withdraw():
    actual_result = withdraw(100000,20000)
    expected_result = 80000
    assert actual_result == expected_result

def test_insufficient_balance():
    actual_result = withdraw(1000,100)
    expected_result = 900
    assert actual_result == expected_result

def test_valid_pin():
    actual_result = is_valid_pin("2026")
    expected_result = True
    assert actual_result == expected_result

def test_invalid_pin():
    actual_result = is_valid_pin(2626)
    expected_result = False
    assert actual_result == expected_result

def test_check_balance():
    actual_result = check_balance(1000)