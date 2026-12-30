def test_payment_success():
    print("Executing successful payment test")
    assert False

def test_payment_failure():
    print("Executing failed payment test")
    assert False

def test_payment_refund():
    print("Executing refund payment test")
    assert False

# Run all test cases : python -m pytest
# Run with detailed information: python -m pytest -v
# display print statements : python -m pytest -s
# combine above two : python -m pytest -vs
# run particular file : python -m pytest test_payment.py -v
# run test matching keyword : python -m pytest -k "payment" -v
# stop execution after the first failure : python -m pytest -x -v
# stop execution after two failure: python -m pytest --maxfail=2 -v