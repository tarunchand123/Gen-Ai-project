
import requests
from dotenv import load_dotenv
load_dotenv()
from typing import Annotated
from langchain_core.tools import tool, InjectedToolArg

@tool
def get_conversion_factor(Base_currency: str, target_currency: str) -> float:
    """This function fetches the currency conversion factor between a given base currency and target currency."""

    url = f"https://v6.exchangerate-api.com/v6/ff01149e03fd7c2bba31d4af/latest/{Base_currency}"

    response = requests.get(url)
    data = response.json()

    return data["conversion_rates"][target_currency]

@tool
def convert(base_currency_value: int, conversion_rate: Annotated[float, InjectedToolArg]) -> float:
  """
  given a currency conversion rate this function calculates the target currency value from a given base currency value
  """

  return base_currency_value * conversion_rate


rate = get_conversion_factor.invoke({'Base_currency':'USD','target_currency':'INR'})  # <- yahan 'Base_currency' kiya
print(rate)
print(convert.invoke({"base_currency_value": 10, "conversion_rate": rate}))

# print(
#     get_conversion_factor.invoke({
#         "Base_currency": "USD",
#         "target_currency": "INR"
#     })
# )