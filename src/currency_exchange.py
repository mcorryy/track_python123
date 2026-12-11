import requests


class CurrencyExchangeClient:
    def __init__(self, base_url: str = "https://api.nbp.pl") -> None:
        self.base_url = base_url.rstrip("/")

    def get_exchange_rate(self, currency_code: str) -> float:
        url = f"{self.base_url}/api/exchangerates/rates/a/{currency_code}"
        try:
            response = requests.get(url, timeout=3.0)
        except requests.Timeout as e:
            raise TimeoutError("NBP API connection timed out") from e

        if response.status_code == 404:
            raise ValueError(f"Unknown currency code: {currency_code}")
        if response.status_code >= 500:
            raise RuntimeError("Exchange rate service unavailable")

        data = response.json()
        return float(data["rates"][0]["mid"])
