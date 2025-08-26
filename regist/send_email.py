import requests

from create_mail import token_config


def send_email():

    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
        'authorization': f'Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJpYXQiOjE3NTYxNTUzMjgsInJvbGVzIjpbIlJPTEVfVVNFUiJdLCJhZGRyZXNzIjoiZmhhcnQ0MzU0QHBvd2Vyc2NyZXdzLmNvbSIsImlkIjoiNjhhY2NkYmYyMGZmNjU3MjkxMGE5Y2EyIiwibWVyY3VyZSI6eyJzdWJzY3JpYmUiOlsiL2FjY291bnRzLzY4YWNjZGJmMjBmZjY1NzI5MTBhOWNhMiJdfX0.oboRd6h8zbIhV54X5OYJ8Tc0BRl8jJ94xomVlphk4XKLLUHIJ9z8D1q6gmtdyhNxgHG_q8W_1LByboR7x7aAKA',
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
    # ✅ Проверка, есть ли письма
    messages = response_data.get('hydra:member', [])
    if not messages:
        print("Нет писем в ящике")
        return None

    # Если письма есть, берём токен из письма
    response_token = messages[0]['intro'].split(" ")[5]


    # Перезаписываем config.py
    with open("password_registration.py", "w") as f:
        f.write(f'PASSWORD_REGISTRATION = "{response_token}"\n')

    #print("Пароль из письма:", response_token)

    return response_token

email = send_email()
print(email)



