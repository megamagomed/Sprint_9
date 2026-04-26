from api.api_client import APIClient


class Users(APIClient):
    def __init__(self):
        super().__init__()
        self.url = self.url + '/users/'

    def create_user(self, payload: dict):
        return self.request('POST', self.url, payload)
