import requests
from create_mail.create_mail import create_mail_tm_account


class BixbitClient:
    BASE_URL = "https://api.bixbit.io/api/v1/auth"

    def __init__(self):
        # создаём временный ящик
        self.creds = create_mail_tm_account()
        self.email = self.creds["email"]
        self.password = self.creds["password"]
        self.mail_token = self.creds["token"]
        self.jwt_token = None

    # регистрация нового пользователя
    def register(self, username="Иван"):
        data = {
            "username": username,
            "email": self.email,
            "password": {
                "first": self.password,
                "second": self.password,
            },
        }
        resp = requests.post(f"{self.BASE_URL}/registration", json=data)
        resp.raise_for_status()
        print("REGISTER:", resp.status_code, resp.text)
        return resp.json()

    # получить verification code из почты
    def get_verification_code(self):
        headers = {"Authorization": f"Bearer {self.mail_token}"}
        resp = requests.get("https://api.mail.tm/messages", headers=headers)
        resp.raise_for_status()
        msg = resp.json()["hydra:member"][0]
        code = msg["intro"].split(" ")[5]   # ⚠️ зависит от формата письма
        print("CODE:", code)
        return code

    # подтвердить email
    def confirm_email(self, code):
        data = {"email": self.email, "code": code}
        resp = requests.post(f"{self.BASE_URL}/confirm", json=data)
        resp.raise_for_status()
        print("CONFIRM:", resp.status_code, resp.text)
        return resp.json()

    # авторизация
    def login(self):
        data = {"email": self.email, "password": self.password}
        resp = requests.post(f"{self.BASE_URL}/login", json=data)
        resp.raise_for_status()
        self.jwt_token = resp.json().get("token")
        print("LOGIN:", resp.status_code, resp.text)
        return self.jwt_token

    # универсальный метод для запросов с токеном
    def authorized_request(self, method, url, **kwargs):
        if not self.jwt_token:
            raise RuntimeError("Не выполнен login(), токен отсутствует")
        headers = kwargs.pop("headers", {})
        headers["Authorization"] = f"Bearer {self.jwt_token}"
        resp = requests.request(method, url, headers=headers, **kwargs)
        resp.raise_for_status()
        return resp


if __name__ == "__main__":
    client = BixbitClient()
    client.register()
    code = client.get_verification_code()
    client.confirm_email(code)
    token = client.login()
    print("FINAL JWT:", token)

    # пример запроса с авторизацией
    r = client.authorized_request("GET", "https://api.bixbit.io/api/v1/user/me")
    print("USER INFO:", r.json())
