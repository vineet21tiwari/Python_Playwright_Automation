# assert condition
from user_service import *

#Equality assertion
def test_user_count():
    actual_result = get_user_count()
    expected_result = 3
    assert actual_result == expected_result

#Inequality assertion
def test_user_count_not_zero():
    assert get_user_count() != 0

#comparison assertions : < , > , <= , >=
def test_user_age():
    user = get_user_details()

    assert user["age"] >= 18
    assert user["age"] <= 60

#boolean assertions
def test_valid_login():
    result = login("admin","admin123")

    assert login("admin","admin123")
    assert result
    assert result is True


def test_invalid_login():
    result = login("admin", "wrong123")

    assert not result
    assert result is False

#Membership assertions
def test_admin_role_exists():
    roles = get_user_roles()
    assert "Admin" in roles

def test_user_count_with_message():
    actual_result = get_user_count()
    expected_result = 5

    assert actual_result == expected_result , "user count mismatch"