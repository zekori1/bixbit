import json
import requests
import time

BIXBIT_CHECK_URL = "https://api.bixbit.io/api/auth/check"
BIXBIT_USER_URL = "https://api.bixbit.io/api/v1/user"

email = 'morenomark2059@powerscrews.com'
password = 'Test_password123'

"""
Логин и получение токена
"""
payload = {"email": email, "password": password}
headers = {'accept': 'application/json', 'content-type': 'application/json'}

login_resp = requests.post(BIXBIT_CHECK_URL, headers=headers, data=json.dumps(payload))
login_data = login_resp.json()

token = login_data.get('token')
print("Access Token:", token)

"""
Получение информации о пользователе
"""
headers_auth = {'accept': 'application/json', 'authorization': f'Bearer {token}'}
user_resp = requests.get(BIXBIT_USER_URL, headers=headers_auth)
print("User info (before logout):", user_resp.json())

"""
Разлогин
В Bixbit сессия хранится только через токен,
поэтому разлогин — просто обнуление токена
"""

token = None
headers_auth = {'accept': 'application/json', 'authorization': f'Bearer {token}'}
print("Разлогинились, токен обнулён")

"""
Попытка доступа после разлогина
"""
resp_after_logout = requests.get(BIXBIT_USER_URL, headers=headers_auth)
print("Попытка доступа после logout:", resp_after_logout.status_code, resp_after_logout.text)
