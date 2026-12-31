"""LangChain tools and currency list (no Streamlit code)."""
import os
from typing import Annotated

import requests
from langchain_core.tools import InjectedToolArg, tool

CURRENCIES = {
    "USD": "US Dollar", "INR": "Indian Rupee", "EUR": "Euro", "GBP": "British Pound",
    "JPY": "Japanese Yen", "AUD": "Australian Dollar", "CAD": "Canadian Dollar",
    "CHF": "Swiss Franc", "CNY": "Chinese Yuan", "AED": "UAE Dirham",
    "SAR": "Saudi Riyal", "SGD": "Singapore Dollar", "HKD": "Hong Kong Dollar",
    "NZD": "New Zealand Dollar", "ZAR": "South African Rand", "KRW": "South Korean Won",
    "THB": "Thai Baht", "MYR": "Malaysian Ringgit", "IDR": "Indonesian Rupiah",
    "PKR": "Pakistani Rupee", "BDT": "Bangladeshi Taka", "LKR": "Sri Lankan Rupee",
    "NPR": "Nepalese Rupee", "RUB": "Russian Ruble", "BRL": "Brazilian Real",
    "MXN": "Mexican Peso", "TRY": "Turkish Lira", "SEK": "Swedish Krona",
    "NOK": "Norwegian Krone", "QAR": "Qatari Riyal",
}


@tool
def get_conversion_factor(
    Base_currency: str,
    target_currency: str,
    api_key: Annotated[str, InjectedToolArg] = "",
) -> float:
    """This function fetches the currency conversion factor between a given base currency and target currency."""
    key = api_key or os.getenv("EXCHANGE_API_KEY")
    if not key:
        raise ValueError("EXCHANGE_API_KEY is not set.")

    url = f"https://v6.exchangerate-api.com/v6/{key}/latest/{Base_currency}"
    try:
        data = requests.get(url, timeout=15).json()
    except (requests.RequestException, ValueError):
        # "from None" keeps the URL, which contains the key, out of error messages
        raise ValueError("Could not reach the exchange rate service.") from None
    if data.get("result") != "success":
        raise ValueError(data.get("error-type", "API request failed"))
    return data["conversion_rates"][target_currency]


@tool
def convert(base_currency_value: float, conversion_rate: Annotated[float, InjectedToolArg]) -> float:
    """
    given a currency conversion rate this function calculates the target currency value from a given base currency value
    """
    return base_currency_value * conversion_rate
