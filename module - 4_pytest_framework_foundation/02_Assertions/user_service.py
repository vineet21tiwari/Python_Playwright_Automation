def login(username,password):
    if username == "admin" and password == "admin123":
        return True
    return False

def get_user_details():
    return {
        "username": "admin",
        "age":25,
        "role":"Admin",
        "active": True
    }

def get_user_roles():
    return ["Admin","Manager","Employee"]

def get_user_count():
    return 3

def find_user(username):
    if username == "admin" :
        return "Admin"
    return None