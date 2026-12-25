from bank import deposit, withdraw, is_valid_pin, check_balance


def test_deposit():
    actual_amount = deposit(1000,2000)
    expected_amount = 3000
    assert actual_amount == expected_amount

def test_withdraw():
    actual_amount = withdraw(2000,1000)
    expected_amount = 1000
    assert actual_amount == expected_amount

def test_insufficient_balance():
    actual_amount = withdraw(1000,2000)
    expected_amount = -1000
    assert actual_amount == expected_amount


def test_valid_pin():
     actual_pin = is_valid_pin(5464)
     expected_pin = True
     assert actual_pin == expected_pin

def test_invalid_pin():
     actual_pin = is_valid_pin(54600)
     expected_pin = False
     assert actual_pin == expected_pin

def test_check_balance():
    actual_balance = check_balance(2000)
    expected_balance = 2000
    assert actual_balance == expected_balance


