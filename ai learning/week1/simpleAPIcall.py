import requests

try:
    response = requests.get("https://api.coinbase.com/v2/currencies", timeout=10)
    response.raise_for_status()
    data = response.json()
    print(data)
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
