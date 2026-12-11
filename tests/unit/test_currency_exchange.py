import pytest
import requests
import responses

from src.currency_exchange import CurrencyExchangeClient

pytestmark = pytest.mark.unit


@responses.activate
def test_should_return_valid_exchange_rate() -> None:
    responses.add(
        responses.GET,
        "https://api.nbp.pl/api/exchangerates/rates/a/EUR",
        json={"table": "A", "currency": "euro", "code": "EUR", "rates": [{"mid": 4.32}]},
        status=200,
    )

    client = CurrencyExchangeClient()
    assert client.get_exchange_rate("EUR") == 4.32


@responses.activate
def test_should_raise_value_error_on_404_unknown_currency() -> None:
    responses.add(
        responses.GET,
        "https://api.nbp.pl/api/exchangerates/rates/a/XYZ",
        status=404,
    )

    client = CurrencyExchangeClient()
    with pytest.raises(ValueError, match="Unknown currency code: XYZ"):
        client.get_exchange_rate("XYZ")


@responses.activate
def test_should_raise_runtime_error_on_503_service_outage() -> None:
    responses.add(
        responses.GET,
        "https://api.nbp.pl/api/exchangerates/rates/a/USD",
        status=503,
    )

    client = CurrencyExchangeClient()
    with pytest.raises(RuntimeError, match="Exchange rate service unavailable"):
        client.get_exchange_rate("USD")


@responses.activate
def test_should_raise_timeout_error_on_network_timeout() -> None:
    responses.add(
        responses.GET,
        "https://api.nbp.pl/api/exchangerates/rates/a/GBP",
        body=requests.Timeout("Connection timed out"),
    )

    client = CurrencyExchangeClient()
    with pytest.raises(TimeoutError, match="timed out"):
        client.get_exchange_rate("GBP")
