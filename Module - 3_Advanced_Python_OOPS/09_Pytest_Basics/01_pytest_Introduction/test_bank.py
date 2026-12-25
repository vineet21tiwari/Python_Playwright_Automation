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




# def test_valid_pin():




# def test_invalid_pin():




 # def test_check_balance():

