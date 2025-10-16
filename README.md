
# ⚡ Django Binance Futures Trading API

A minimal Django REST backend for **automated Binance Futures trading**.

You can:
- Place **Buy / Long / Short** trades with one POST call  
- Attach **Take Profit (TP)** and **Stop Loss (SL)** instantly  
- Check **Futures wallet balance**

---

## 🚀 Features

| Endpoint | Method | Description |
|-----------|--------|--------------|
| `/api/trade/` | `POST` | Open a futures position with TP & SL |
| `/api/futures_balance/` | `GET` | Fetch your Binance Futures wallet balance |

---

## ⚙️ Requirements


Python 3.10+
Django 4+
djangorestframework
python-binance
python-dotenv
`

Install dependencies:


pip install django djangorestframework python-binance python-dotenv


---

## 🔑 Environment Setup

Create a `.env` file in your project root:


BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here


To use **testnet** safely:

python
client = Client(api_key, api_secret, testnet=True)


---

## 🧩 Project Structure


trader/
│
├── api/
│   ├── views.py
│   ├── urls.py
│   └── __init__.py
│
├── trader/
│   ├── settings.py
│   ├── urls.py
│   └── __init__.py
│
├── manage.py
└── .env


---

## 🔥 API Endpoints

### 1️⃣ Place Trade

`POST /api/trade/`

#### Example Request

json
{
  "symbol": "FORUSDT",
  "side": "buy",        // "buy", "long", "sell", or "short"
  "size": 1000,
  "tp": 1.05,
  "sl": 0.93
}


#### Example Response

json
{
  "status": "ok",
  "symbol": "FORMUSDT",
  "side": "BUY",
  "size": 50,
  "tp": 1.05,
  "sl": 0.93
}


✅ Notes:

* `side` accepts `"buy" | "long" | "sell" | "short"`
* Automatically sets leverage (default 10×)
* Checks Binance min notional (`≥ 5 USDT`) before submitting

---

### 2️⃣ Get Futures Balance

`GET /api/futures_balance/`

#### Example Response

json
{
  "status": "ok",
  "usdt": {
    "asset": "USDT",
    "balance": "125.341",
    "availableBalance": "123.512"
  }
}


---

## 🧠 Common Binance Errors

| Code    | Message                      | Meaning                                |
| ------- | ---------------------------- | -------------------------------------- |
| `-2019` | Margin is insufficient       | Not enough USDT in Futures wallet      |
| `-4164` | Order's notional must be ≥ 5 | Trade size too small                   |
| `-2021` | Invalid stop price           | TP or SL is too close to current price |

---

## 🧰 Developer Tips

* Always test with `testnet=True` first.
* Run your server:

  
  python manage.py runserver
  
* Check your **minimum order size** per symbol:

  python
  info = client.futures_exchange_info()
  

---

## 💻 Example Usage (with cURL)


curl -X POST http://127.0.0.1:8000/api/trade/ \
  -H "Content-Type: application/json" \
  -d '{
        "symbol": "FORUSDT",
        "side": "buy",
        "size": 1000,
        "tp": 1.05,
        "sl": 0.93
      }'


---

🧾 **Author:** sarab
💼 **Description:** Simple, fast Django Futures API for trading bots and automation.



