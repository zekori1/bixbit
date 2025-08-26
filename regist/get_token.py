import requests
from faker import Faker
from httplib2.auth import token

import config

fake = Faker()
BASE_URL = "https://api.mail.tm"


# def get_token(email=None, password=None):
#     """
#     Авторизация: если email и пароль не переданы, берет их из config.py
#     """
#     email = email or config.EMAIL
#     password = password or config.PASSWORD
#
#     data = {"address": email, "password": password}
#     resp = requests.post(f"{BASE_URL}/token", json=data)
#     resp.raise_for_status()
#     token = resp.json()["token"]
#     print(f"Токен получен: {token}")
#     return token
#     print(token)



# import requests
# import config
#
#
# def get_token(email=None, password=None):
#     email = email or config.EMAIL
#     password = password or config.PASSWORD
#
#     headers = {
#         "accept": "application/json",
#         "content-type": "application/json",
#         "user-agent": "Mozilla/5.0",
#     }
#
#     json_data = {
#         "address": email,
#         "password": password
#     }
#
#     response = requests.post('https://api.mail.tm/token', headers=headers, json=json_data)
#
#     print("📩 Ответ от API:", response.json())
#     return response.json().get("token")
#
#
# token = get_token()
# print("🔑 Токен:", token)


import requests
import config


def get_token(email=None, password=None):
    email = email or config.EMAIL
    password = password or config.PASSWORD

    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "user-agent": "Mozilla/5.0",
    }

    json_data = {
        "address": email,
        "password": password
    }

    response = requests.post("https://api.mail.tm/token", headers=headers, json=json_data)
    data = response.json()

    token = data.get("token")

    # Перезаписываем config.py
    with open("token_config.py", "w") as f:
        f.write(f'TOKEN = "{token}"\n')


    return token

token = get_token()
print(token)


