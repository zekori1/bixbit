import requests

from create_mail.create_mail import create_mail_tm_account

def registration():
    creds = create_mail_tm_account()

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
    'email': creds["email"],
    'password': {
        'first': creds["password"],
        'second': creds["password"],
    },
    }

    response = requests.post('https://api.bixbit.io/api/v1/auth/registration', headers=headers, json=json_data)
    print(response.json())
    print(response.status_code)
    print(response.text)
    print(response.status_code, response.text)

registration()

# def create_account():
#     creds = create_mail_tm_account()
#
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
#         "address": creds["email"],
#         "password": creds["password"]
#     }
#
#     response = requests.post('https://api.mail.tm/token', headers=headers, json=json_data)
#     print(response.json())
#     print(response)


# # Note: json_data will not be serialized by requests
# # exactly as it was in the original request.
# #data = '{"address":"test_account2025@powerscrews.com","password":"test_test"}'
# #response = requests.post('https://api.mail.tm/token', headers=headers, data=data)
import pprint

import requests

def send_token_for_email():

    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
        'authorization': f'Bearer {}.eyJpYXQiOjE3NTU5NzcyNDYsInJvbGVzIjpbIlJPTEVfVVNFUiJdLCJhZGRyZXNzIjoidGVzdF9hY2NvdW50MjAyNUBwb3dlcnNjcmV3cy5jb20iLCJpZCI6IjY4YWExNTE4ZDlkMzJhM2E2YTAzZjUxYiIsIm1lcmN1cmUiOnsic3Vic2NyaWJlIjpbIi9hY2NvdW50cy82OGFhMTUxOGQ5ZDMyYTNhNmEwM2Y1MWIiXX19.e7AiiQ1KJYFIObLydr6lulFZKTEu_BgZvxalK5HiBXJFJZVRw4-M7TcXLJ2hfeKOOsjfe9GUDcshfCsuKN4UYw',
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
    response_token = (response.json()['hydra:member'][0]['intro'].split(" ")[5])
    print(response_token)
    return response_token
#
#
# import requests
#
# def accept_token(response_token):
#
#     headers = {
#         'accept': 'application/json, text/plain, */*',
#         'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
#         'content-type': 'application/json;charset=UTF-8',
#         'origin': 'https://ams.bixbit.io',
#         'priority': 'u=1, i',
#         'referer': 'https://ams.bixbit.io/',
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
#         'code': response_token,
#     }
#
#     response = requests.post('https://api.bixbit.io/api/v1/auth/verification/accept', headers=headers, json=json_data)

    # Note: json_data will not be serialized by requests
    # exactly as it was in the original request.
    #data = '{"code":"8e360474-af00-4f58-8e8d-9f44a28db70e"}'
    #response = requests.post('https://api.bixbit.io/api/v1/auth/verification/accept', headers=headers, data=data)