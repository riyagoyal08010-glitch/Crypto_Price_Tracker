import requests
import time
import colorama

URL = "https://api.coingecko.com/api/v3/simple/price"

print("!Welcome to the Crypto-Currency Tracker!")

coin = input("Enter the crypto currency (bitcoin, ethereum, dogecoin...) : ").lower
currency = input("Enter the currency (usd, inr....) : ").lower
params = {"ids" : coin ,
          "vs_currencies" : currency , 
          "include_24hr_change" : True}

response = requests.get(URL , params = params)
if response.status_code == 200:
    data = response.json()
    print(data)

    if not data:
        print("No data found. Please check the coin names.")
    else:
        print("\n📊 Current Prices:")
        for coin, info in data.items():
            price = info[currency]
            change = info.get(f"{currency}_24h_change", 0)
            symbol = "📈" if change > 0 else "📉"
            print(f"→ {coin.capitalize()}: {symbol} {price:.2f} {currency.upper()} ({change:.2f}% 24h)")
else:
    print("Error fetching data. Status code:", response.status_code)

time.sleep(10)
