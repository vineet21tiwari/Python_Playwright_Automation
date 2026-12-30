# Test Discovery : process through which pytest automatically identifies test files,
# test functions and test classes


# by default pytest follows below naming convention:

# Component                   Naming Convention
# test file                   test_*.py or *_test.py
# test function               test_*
# test class                  Test*
# test method                 test_*

def test_valid_login():
    assert True

def test_invalid_login():
    assert True

def verify_username():
    assert True

def login_test():
    assert True