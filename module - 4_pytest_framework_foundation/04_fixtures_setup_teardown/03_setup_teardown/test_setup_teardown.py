import pytest


@pytest.fixture
def credentials():
    print("preparing credentials")

    return {
        "username": "admin",
        "password": "password",
    }

@pytest.fixture # decorator
def config():
    print("preparing config")

    return {
        "url": "https://example.com",
        "timeout": 10,
    }
@pytest.fixture
def browser():
    print("opening browser")

    yield "chrome"

    print("closing browser")

def test_login(credentials, config, browser):
    print("executing login test")
    print("username: ", credentials["username"])
    print("password: ", credentials["password"])
    print("browser: ", browser)
    print("website", config["url"])

    assert browser == "chrome"
    assert credentials["username"] == "admin"
    assert credentials["password"] == "password"

# # yield :
#     opening and closing a browser
#     connecting and disconnecting a database
#     creating and deleting temporary file
#
# # return :
#     provide some details like username, password, configuration