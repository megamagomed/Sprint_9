from requests import post, Response


class APIClient:
    def __init__(self):
        self.headers = {'Content-Type': 'application/json'}
        self.url = 'https://foodgram-backend-1.prakticum-team.ru/api'

    def request(
        self,
        method: str,
        url: str,
        json: dict | None = None,
        headers: dict | None = None,
    ) -> Response:
        match method:
            case "POST":
                return post(url=url, json=json, headers=headers if headers else self.headers)
            case _:
                raise ValueError(f"Unsupported method: {method}")
