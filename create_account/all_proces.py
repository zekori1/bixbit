# import json
# import config
# import requests
# from faker import Faker
#
# fake = Faker()
# BASE_URL = "https://api.mail.tm"
#
# def create_account():
#     password = "Test_password123"
#
#     # Получаем домен
#     domain_resp = requests.get(f"{BASE_URL}/domains")
#     domain_resp.raise_for_status()
#     domain = domain_resp.json()["hydra:member"][0]["domain"]
#
#     # Генерируем email
#     username = fake.user_name()
#     email = f"{username}@{domain}"
#
#     data = {
#         "address": email,
#         "password": password
#     }
#
#     resp = requests.post(f"{BASE_URL}/accounts", json=data)
#     resp.raise_for_status()
#     print(f"Аккаунт создан: {email}")
#     print(resp)
#     # Возвращаем email и пароль
#     return email, password
#
#
#
# def registration(email, password):
#     headers = {
#         'accept': 'application/json, text/plain, */*',
#         'content-type': 'application/json;charset=UTF-8',
#         'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)',
#     }
#
#     json_data = {
#         'username': 'Иван',
#         'email': email,
#         'password': {'first': password, 'second': password},
#     }
#
#     response = requests.post('https://api.bixbit.io/api/v1/auth/registration',
#                              headers=headers, json=json_data)
#     print(response.status_code, response.text)
#     return response
#
#
#
# import requests
#
# def get_token(email, password):
#     headers = {
#         "accept": "application/json",
#         "content-type": "application/json",
#         "user-agent": "Mozilla/5.0",
#     }
#
#     json_data = {"address": email, "password": password}
#
#     response = requests.post("https://api.mail.tm/token", headers=headers, json=json_data)
#     data = response.json()
#     token = data.get("token")
#     print(response.json())
#     return token
#
# def send_email(token):
#     headers = {
#         'accept': '*/*',
#         'authorization': f'Bearer {token}',
#         'user-agent': 'Mozilla/5.0',
#     }
#
#     response = requests.get('https://api.mail.tm/messages', headers=headers)
#     response_data = response.json()
#
#     messages = response_data.get('hydra:member', [])
#     if not messages:
#         print("Нет писем в ящике")
#         return None
#
#     # Берем первый токен из письма
#     response_token = messages[0]['intro'].split(" ")[5]
#     print(response_token)
#     return response_token
#
# def accept_token(email_token):
#     headers = {
#         'accept': 'application/json, text/plain, */*',
#         'content-type': 'application/json;charset=UTF-8',
#         'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)',
#     }
#
#     json_data = {'code': email_token}
#     response = requests.post('https://api.bixbit.io/api/v1/auth/verification/accept',
#                              headers=headers, json=json_data)
#     print(response.status_code, response.text)
#     return response
#
#
# def check_token_bixbt():
#
#     DEFAULT_MAIL_PASSWORD = "Test_password123"
#
#     url = "https://api.bixbit.io/api/auth/check"
#
#     payload = json.dumps({
#       "email": config.EMAIL,
#       "password": DEFAULT_MAIL_PASSWORD
#     })
#     headers = {
#       'accept': 'application/json, text/plain, */*',
#       'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
#       'content-type': 'application/json',
#       'origin': 'https://ams.bixbit.io',
#       'priority': 'u=1, i',
#       'referer': 'https://ams.bixbit.io/',
#       'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
#       'sec-ch-ua-mobile': '?0',
#       'sec-ch-ua-platform': '"macOS"',
#       'sec-fetch-dest': 'empty',
#       'sec-fetch-mode': 'cors',
#       'sec-fetch-site': 'same-site',
#       'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36'
#     }
#
#     response = requests.request("POST", url, headers=headers, data=payload)
#     token_check = response.json()
#     print(token_check)
#     #check = (token_check['token'])
#     #return check
# check_token_bixbt()
#
#
# import requests
#
# def users(token_check):
#
#     url = "https://api.bixbit.io/api/v1/user"
#
#     payload = {}
#     headers = {
#       'accept': 'application/json, text/plain, */*',
#       'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
#       'authorization': f'Bearer {token_check}',
#       'origin': 'https://ams.bixbit.io',
#       'priority': 'u=1, i',
#       'referer': 'https://ams.bixbit.io/',
#       'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
#       'sec-ch-ua-mobile': '?0',
#       'sec-ch-ua-platform': '"macOS"',
#       'sec-fetch-dest': 'empty',
#       'sec-fetch-mode': 'cors',
#       'sec-fetch-site': 'same-site',
#       'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36'
#     }
#
#     response = requests.request("GET", url, headers=headers, data=payload)
#
#     #pprint.pprint(response.json())
#     return response.json()
# token = check_token_bixbt()
# users(token)


import json
import requests
from faker import Faker
import time

fake = Faker()
BASE_MAIL_URL = "https://api.mail.tm"
BIXBIT_REG_URL = "https://api.bixbit.io/api/v1/auth/registration"
BIXBIT_VERIFY_URL = "https://api.bixbit.io/api/v1/auth/verification/accept"
BIXBIT_CHECK_URL = "https://api.bixbit.io/api/auth/check"
BIXBIT_USER_URL = "https://api.bixbit.io/api/v1/user"

DEFAULT_PASSWORD = "Test_password123"

"""
1: Создание уникального временного email
"""
def create_mail_account(retries=5):
    for attempt in range(retries):

        domain_resp = requests.get(f"{BASE_MAIL_URL}/domains")
        domain_resp.raise_for_status()
        domain = domain_resp.json()["hydra:member"][0]["domain"]
        username = f"{fake.user_name()}{fake.random_int(1000,9999)}"
        email = f"{username}@{domain}"


        data = {"address": email, "password": DEFAULT_PASSWORD}
        resp = requests.post(f"{BASE_MAIL_URL}/accounts", json=data)

        if resp.status_code == 201:
            print(f"[MAIL] Аккаунт создан: {email}")
            return email, DEFAULT_PASSWORD
        else:
            print(f"[MAIL] Ошибка создания аккаунта (попытка {attempt+1}/{retries}): {resp.status_code} {resp.text}")
            time.sleep(1)

    raise RuntimeError("Не удалось создать уникальный email после нескольких попыток")


time.sleep(2)

"""
2. Регистрация на Bixbit 
"""


def register_bixbit(email):
    DEFAULT_MAIL_PASSWORD = "Test_password123"

    headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
    'content-type': 'application/json;charset=UTF-8',
    'origin': 'https://ams.bixbit.io',
    'priority': 'u=1, i',
    'referer': 'https://ams.bixbit.io/',
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
    }

    json_data = {
    'username': 'Иван',
    'email': email,
    'password': {
        'first': DEFAULT_MAIL_PASSWORD,
        'second': DEFAULT_MAIL_PASSWORD,
    },
    }

    response = requests.post('https://api.bixbit.io/api/v1/auth/registration', headers=headers, json=json_data)
    print(response.json())
    print(response.status_code)
    print(response.text)
    print(response.status_code, response.text)



"""
 3: Получаем токен для почты
"""
def get_token(email, password=DEFAULT_PASSWORD, wait_seconds=5, retries=10):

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
    print(token)
    time.sleep(5)

    return token

time.sleep(2)
"""
4: Получаем токен письма
"""

def send_email(token, wait_seconds=5, retries=10):

    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
        'authorization': f'Bearer {token}',
        'if-none-match': '"0a4f448ec35e5f2e298782d9de55c215"',
        'origin': 'https://mail.tm',
        'priority': 'u=1, i',
        'referer': 'https://mail.tm/',
        'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"macOS"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
    }

    response = requests.get('https://api.mail.tm/messages', headers=headers)
    response_data = response.json()
    print(response_data)

    messages = response_data.get('hydra:member', [])
    if not messages:
        print("Нет писем в ящике")
        return None

    response_token = messages[0]['intro'].split(" ")[5]
    print("Пароль из письма:", response_token)

    return response_token

"""
5. Подтверждение регистрации
"""

def accept_token(response_token):

    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
        'content-type': 'application/json;charset=UTF-8',
        'origin': 'https://ams.bixbit.io',
        'priority': 'u=1, i',
        'referer': 'https://ams.bixbit.io/',
        'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"macOS"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
    }

    json_data = {
        'code': response_token,
    }

    response = requests.post('https://api.bixbit.io/api/v1/auth/verification/accept', headers=headers, json=json_data)
    print(response.json())
    print(response.status_code)
    print(response.text)
    print(response.status_code, response.text)

"""
6: Проверка токена и получение информации о пользователе
"""

def check_bixbit(email):
    payload = json.dumps({"email": email, "password": DEFAULT_PASSWORD})
    headers = {'accept': 'application/json', 'content-type': 'application/json'}
    response = requests.post(BIXBIT_CHECK_URL, headers=headers, data=payload)
    token = response.json().get('token')
    print(f"[BIXBIT] Токен авторизации: {token}")
    return token

def get_user_info(token):
    headers = {'accept': 'application/json', 'authorization': f'Bearer {token}'}
    response = requests.get(BIXBIT_USER_URL, headers=headers)
    print(f"[BIXBIT] User info: {response.json()}")
    return response.json()


def main():
    email, password = create_mail_account()
    register_bixbit(email)
    email_token = get_token(email, password)
    response_token = send_email(email_token)
    accept_token(response_token)
    token = check_bixbit(email)
    if token:
        get_user_info(token)

if __name__ == "__main__":
    main()

