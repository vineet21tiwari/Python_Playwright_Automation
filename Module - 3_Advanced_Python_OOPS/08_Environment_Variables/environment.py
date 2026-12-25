import os
from dotenv import load_dotenv

load_dotenv()

base_url = os.getenv("BASE_URL")
username = os.getenv("APP_USERNAME")
password = os.getenv("APP_PASSWORD")
browser = os.getenv("BROWSER")
environment = os.getenv("ENVIRONMENT")

print("Base URL:",base_url)
print("Username:",username)
print("Password:",password)
print("Browser:",browser)
print("Environment:",environment)