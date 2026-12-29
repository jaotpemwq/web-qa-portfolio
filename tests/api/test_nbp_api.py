import pytest
import requests

BASE_URL = "https://api.nbp.pl/api/exchangerates/rates/a"
HEADERS = {"Accept": "application/json"}


@pytest.mark.parametrize("currency_code", ["EUR", "USD", "CHF"])
def test_valid_currency_returns_expected_schema(currency_code: str) -> None:
    response = requests.get(
        f"{BASE_URL}/{currency_code.lower()}/last/5/",
        headers=HEADERS,
        timeout=10,
    )

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 5

    payload = response.json()
    assert payload["code"] == currency_code
    assert len(payload["rates"]) == 5

    first_rate = payload["rates"][0]
    assert {"no", "effectiveDate", "mid"}.issubset(first_rate.keys())
    assert isinstance(first_rate["mid"], (int, float)) and first_rate["mid"] > 0


def test_unknown_currency_returns_404() -> None:
    response = requests.get(f"{BASE_URL}/zzz/last/5/", headers=HEADERS, timeout=10)
    assert response.status_code == 404


def test_limit_exceeded_returns_400() -> None:
    response = requests.get(f"{BASE_URL}/eur/last/300/", headers=HEADERS, timeout=10)
    assert response.status_code == 400
