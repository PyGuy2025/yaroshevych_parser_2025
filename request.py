import requests
from fake_useragent import FakeUserAgent


class RequestEngine:
    @staticmethod
    def request(url: str, params: dict | None = None) -> requests.Response:
        ua = FakeUserAgent(platforms='desktop')
        response = requests.get(
            url, params=params, headers={"User-Agent": ua.random}
        )

        return response
