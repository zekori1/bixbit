import pprint

import requests
import json
import config


def check_token_bixbt():

    DEFAULT_MAIL_PASSWORD = "Test_password123"

    url = "https://api.bixbit.io/api/auth/check"

    payload = json.dumps({
      "email": config.EMAIL,
      "password": DEFAULT_MAIL_PASSWORD
    })
    headers = {
      'accept': 'application/json, text/plain, */*',
      'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
      'content-type': 'application/json',
      'origin': 'https://ams.bixbit.io',
      'priority': 'u=1, i',
      'referer': 'https://ams.bixbit.io/',
      'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
      'sec-ch-ua-mobile': '?0',
      'sec-ch-ua-platform': '"macOS"',
      'sec-fetch-dest': 'empty',
      'sec-fetch-mode': 'cors',
      'sec-fetch-site': 'same-site',
      'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36'
    }

    response = requests.request("POST", url, headers=headers, data=payload)
    token_check = response.json()
    print(token_check)
    #check = (token_check['token'])
    #return check
check_token_bixbt()


import requests

def users(token_check):

    url = "https://api.bixbit.io/api/v1/user"

    payload = {}
    headers = {
      'accept': 'application/json, text/plain, */*',
      'accept-language': 'en-US,en;q=0.9,ru-RU;q=0.8,ru;q=0.7',
      'authorization': f'Bearer {token_check}',
      'origin': 'https://ams.bixbit.io',
      'priority': 'u=1, i',
      'referer': 'https://ams.bixbit.io/',
      'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
      'sec-ch-ua-mobile': '?0',
      'sec-ch-ua-platform': '"macOS"',
      'sec-fetch-dest': 'empty',
      'sec-fetch-mode': 'cors',
      'sec-fetch-site': 'same-site',
      'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36'
    }

    response = requests.request("GET", url, headers=headers, data=payload)

    #pprint.pprint(response.json())
    return response.json()
token = check_token_bixbt()
users(token)
