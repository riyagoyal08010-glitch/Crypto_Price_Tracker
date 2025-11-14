
# 💰 Crypto-Currency Price Tracker (Python)

![Badge](https://img.shields.io/badge/Language-Python-blue)
![Badge](https://img.shields.io/badge/API-CoinGecko-green)
![Badge](https://img.shields.io/badge/Category-CLI%20Tool-orange)
![Badge](https://img.shields.io/badge/Status-Active-brightgreen)

A simple and interactive **real-time Crypto Price Tracker** built using Python.  
It fetches **live cryptocurrency prices** along with **24-hour price change** using the public CoinGecko API.  
Supports multiple cryptocurrencies such as *Bitcoin, Ethereum, Dogecoin,* and more — as well as multiple currencies like *USD, INR, EUR*.

---

## 🚀 Features

- 📡 **Live crypto price fetching** using CoinGecko API  
- 📉📈 Shows **24-hour percentage change**  
- 🔄 Supports **multiple cryptocurrencies** (bitcoin, ethereum, solana, dogecoin...)  
- 💱 Supports **multiple currencies** (usd, inr, eur, gbp...)  
- 🧭 Clean CLI output with arrows indicating **price rise or fall**  
- ✔ Beginner-friendly script using Python & requests  

---

## 🧠 How It Works

1. User enters the **crypto name** (`bitcoin`, `ethereum`, `dogecoin`, etc.)  
2. User enters the **currency** (`usd`, `inr`, etc.)  
3. Script sends a request to the **CoinGecko API**  
4. Displays:  
   - Current price  
   - 24h price change  
   - Trend indicator (📈 up / 📉 down)

---

## 📂 Project Structure

```
crypto-tracker/
│
├── CryptoPriceTracker.py    # Main script
└── README.md            # Documentation
└── LICENSE           
```

---

## ▶️ How to Run

### 1️⃣ Install required package:
```bash
pip install requests
```

### 2️⃣ Run the script:
```bash
python CryptoPriceTracker.py
```

---

## 📌 Sample Output

```
!Welcome to the Crypto-Currency Tracker!
Enter the cryptocurrency (bitcoin, ethereum, dogecoin...): bitcoin
Enter the currency (usd, inr...): usd

📊 Current Price Details:
→ Bitcoin: 📈 64328.42 USD (2.41% in 24h)
```

---

## 🛠 Requirements

- Python 3.7+  
- requests  

Install:
```bash
pip install requests
```

---

## 🌟 Future Improvements

- Track multiple coins in one view  
- Add price alerts  
- Add graphical dashboard using Tkinter / Streamlit  
- Auto-refresh every X seconds  
- Export price history  

---

## 🛡 License  
MIT License

---

## 👤 Author  
**riyagoyal08010-glitch**

