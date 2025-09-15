import sys
import requests

if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

try:
    n = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

API_KEY = "f56a76a71fb3b390b63afce92ddd99b14e28b8e30535e0984d7b1e6dc1643d4d"
URL = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"

try:
    response = requests.get(URL)
    response.raise_for_status()
    data = response.json()
    price_usd = float(data["data"]["priceUsd"])
except requests.RequestException:
    sys.exit("Error: Could not retrieve Bitcoin price.")
except (KeyError, ValueError):
    sys.exit("Error: Unexpected response format from API.")

total_cost = n * price_usd
print(f"${total_cost:,.4f}")
