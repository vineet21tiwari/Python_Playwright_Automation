from calculator import *

def test_add():
    actual_result = add(10,20)
    expected_result = 30
    assert actual_result == expected_result
def test_subtract():
    actual_result = subtract(20,10)
    expected_result = 10
    assert actual_result == expected_result
def test_multiply():
    actual_result = multiply(10,20)
    expected_result = 200
    assert actual_result == expected_result