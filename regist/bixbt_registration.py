import requests
import config


def registration():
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
    'email': config.EMAIL,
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

registration()




