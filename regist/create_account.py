import time


"""
Создаёт временную почту ( mail.py)

Регистрирует пользователя в Bixbit ( client.py)

Получает код подтверждения из письма

Подтверждает электронную почту

Логинится и получает JWT

Делает пример запроса с авторизацией ( authorized_request)
"""



import requests
# from faker import Faker
#
# fake = Faker()
#
#
#
# def created_email():
#     username = fake.user_name()
#     print(username)
#     headers = {
#         'accept': 'application/json',
#         'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
#         'content-type': 'application/json',
#         'origin': 'https://mail.tm',
#         'priority': 'u=1, i',
#         'referer': 'https://mail.tm/',
#         'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
#         'sec-ch-ua-mobile': '?0',
#         'sec-ch-ua-platform': '"macOS"',
#         'sec-fetch-dest': 'empty',
#         'sec-fetch-mode': 'cors',
#         'sec-fetch-site': 'same-site',
#         'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
#     }
#
#     json_data = {
#         'address': 'test_5@powerscrews.com',
#         'password': 'test_test6',
#     }
#
#     response = requests.post('https://api.mail.tm/token', headers=headers, json=json_data)
#     print(response.json())
#     print(response)
#
#
# import requests
#
# headers = {
#     'accept': 'application/json',
#     'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
#     'content-type': 'application/json',
#     'origin': 'https://mail.tm',
#     'priority': 'u=1, i',
#     'referer': 'https://mail.tm/',
#     'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
#     'sec-ch-ua-mobile': '?0',
#     'sec-ch-ua-platform': '"macOS"',
#     'sec-fetch-dest': 'empty',
#     'sec-fetch-mode': 'cors',
#     'sec-fetch-site': 'same-site',
#     'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
# }
#
# json_data = {
#     'address': 'test_6@powerscrews.com',
#     'password': 'test_test6',
# }
#
# response = requests.post('https://api.mail.tm/token', headers=headers, json=json_data)
# print(response)
# Note: json_data will not be serialized by requests
# exactly as it was in the original request.
#data = '{"address":"test_1@powerscrews.com","password":"test_test6"}'
#response = requests.post('https://api.mail.tm/token', headers=headers, data=data)


# import requests
# from faker import Faker
#
# fake = Faker()
# time.sleep(3)
# def create_mail_tm_account():
#     password = "Test_password123"
#
#
#     domain_resp = requests.get("https://api.mail.tm/domains")
#     domain_resp.raise_for_status()
#     domain = domain_resp.json()["hydra:member"][0]["domain"]
#
#
#     username = fake.user_name()
#     address = f"{username}@{domain}"
#
#
#     account_resp = requests.post(
#         "https://api.mail.tm/accounts",
#         json={"address": address, "password": password},
#         headers={"accept": "application/json", "content-type": "application/json"}
#     )
#     account_resp.raise_for_status()
#
#     # авторизация и получение токена
#     token_resp = requests.post(
#         "https://api.mail.tm/token",
#         json={"address": address, "password": password},
#         headers={"accept": "application/json", "content-type": "application/json"}
#     )
#     token_resp.raise_for_status()
#     token = token_resp.json()["token"]
#
#     return {
#         "email": address,
#         "password": password,
#         "token": token
#     }
#
#
# creds = create_mail_tm_account()
# print("Email:", creds["email"])
# print("Пароль:", creds["password"])
# print("Токен:", creds["token"])


# import requests
# from faker import Faker
# import time
#
# fake = Faker()
#
#
# def create_mail_tm_account():
#     # Получаем список доступных доменов
#     domain_resp = requests.get("https://api.mail.tm/domains")
#     domain_resp.raise_for_status()
#     domains = domain_resp.json().get("hydra:member", [])
#     if not domains:
#         raise Exception("Нет доступных доменов на mail.tm")
#
#     domain = domains[0]["domain"]
#
#     # Генерируем уникальный username
#     timestamp = int(time.time())
#     username = f"{fake.user_name()}{timestamp}"
#     address = f"{username}@{domain}"
#
#     password = "Test_password123"
#
#     payload = {
#         "address": address,
#         "password": password
#     }
#
#     # Создаём аккаунт
#     account_resp = requests.post("https://api.mail.tm/accounts", json=payload)
#     try:
#         account_resp.raise_for_status()
#     except requests.exceptions.HTTPError as e:
#         # Печатаем полный ответ сервера для отладки
#         print("Ошибка при создании аккаунта:", account_resp.status_code, account_resp.text)
#         raise e
#
#     # авторизация и получение токена
#         token_resp = requests.post(
#             "https://api.mail.tm/token",
#             json={"address": address, "password": password},
#             headers={"accept": "application/json", "content-type": "application/json"}
#         )
#         token_resp.raise_for_status()
#         token = token_resp.json()["token"]
#
#     # Возвращаем адрес, пароль и ID аккаунта
#     account_data = account_resp.json()
#     return {
#         "address": account_data["address"],
#         "password": password,
#          "token": token
#     }
#
#
# # Пример использования
# if __name__ == "__main__":
#     creds = create_mail_tm_account()
#     print(creds)

"""
бывший рабочий код ниже
"""

# import requests
# from faker import Faker
#
# fake = Faker()
# BASE_URL = "https://api.mail.tm"


# def create_account():
#     """
#     Создает новый почтовый аккаунт на mail.tm и возвращает email и пароль.
#     """
#     import config  # Импортируем config для записи
#
#     # Получаем доступные домены
#     domain_resp = requests.get(f"{BASE_URL}/domains")
#     domain_resp.raise_for_status()
#     domain = domain_resp.json()["hydra:member"][0]["domain"]
#
#     # Генерируем username
#     username = fake.user_name()
#     email = f"{username}@{domain}"
#     password = "Test_password123"
#
#     # Создаем аккаунт
#     data = {"address": email, "password": password}
#     resp = requests.post(f"{BASE_URL}/accounts", json=data)
#     resp.raise_for_status()
#     print(f"Аккаунт создан: {email}")
#
#     # Перезаписываем config.py
#     with open("config.py", "w") as f:
#         f.write(f'EMAIL = "{email}"\n')
#         f.write(f'PASSWORD = "{password}"\n')
#
#     return email, password



# def get_token(email, password):
#     """
#     Авторизация на mail.tm, возвращает токен.
#     """
#     data = {"address": email, "password": password}
#     resp = requests.post(f"{BASE_URL}/token", json=data)
#     resp.raise_for_status()
#     token = resp.json()["token"]
#     print(f"Токен получен: {token}")
#     return token


# def get_latest_email(token):
#     """
#     Получает последнее письмо из почтового ящика.
#     """
#     headers = {"Authorization": f"Bearer {token}"}
#     resp = requests.get(f"{BASE_URL}/messages", headers=headers)
#     resp.raise_for_status()
#     messages = resp.json()["hydra:member"]
#     if not messages:
#         print("Писем нет")
#         return None
#
#     latest = messages[0]
#     message_id = latest["id"]
#
#     # Получаем полное письмо
#     resp = requests.get(f"{BASE_URL}/messages/{message_id}", headers=headers)
#     resp.raise_for_status()
#     full_message = resp.json()
#     print(f"Тема: {full_message['subject']}")
#     print(f"От: {full_message['from']['address']}")
#     print(f"Тело письма: {full_message['text']}")
#     return full_message


# if __name__ == "__main__":
#     email, password = create_account()
    #token = get_token(email, password)
    #email_content = get_latest_email(token)
#
# create_account()
# print()

import requests
from faker import Faker

fake = Faker()
BASE_URL = "https://api.mail.tm"

def create_account():
    password = "Test_password123"

    # Получаем домен
    domain_resp = requests.get(f"{BASE_URL}/domains")
    domain_resp.raise_for_status()
    domain = domain_resp.json()["hydra:member"][0]["domain"]

    # Генерируем email
    username = fake.user_name()
    email = f"{username}@{domain}"

    data = {
        "address": email,
        "password": password
    }

    resp = requests.post(f"{BASE_URL}/accounts", json=data)
    resp.raise_for_status()
    print(f"Аккаунт создан: {email}")
    print(resp)
    # Возвращаем email и пароль
    return email, password


create_account()