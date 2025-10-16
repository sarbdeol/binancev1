import os
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from binance.client import Client
import json
from dotenv import load_dotenv  # ✅ import dotenv
from binance.exceptions import BinanceAPIException
# --- Load environment variables ---
load_dotenv()  # ✅ reads .env file automatically

# Binance Futures Client
api_key = os.getenv("BINANCE_API_KEY")
api_secret = os.getenv("BINANCE_API_SECRET")
print("Using API Key:", api_key)
client = Client(api_key, api_secret)
@csrf_exempt
def futures_balance(request):
    """
    GET /api/futures_balance/
    Returns all Futures wallet balances (e.g., USDT, BUSD)
    """
    try:
        balances = client.futures_account_balance()
        usdt_balance = next((b for b in balances if b["asset"] == "USDT"), None)

        return JsonResponse({
            "status": "ok",
            "balances": balances,
            "usdt": usdt_balance
        }, safe=False)

    except BinanceAPIException as e:
        return JsonResponse({
            "error": f"Binance API Error: {e.message}",
            "code": e.code
        }, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
@csrf_exempt
def trade_symbol(request):
    """
    POST /api/trade/
    Example:
    {
        "symbol": "FORMUSDT",
        "side": "buy",     // or "long", "short", "sell"
        "size": 1000,
        "tp": 1.05,
        "sl": 0.93
    }
    """
    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=400)

    try:
        body = json.loads(request.body)
        symbol = body["symbol"].upper()
        side_input = body["side"].strip().lower()
        size = float(body["size"])
        tp = float(body["tp"])
        sl = float(body["sl"])

        # Normalize side keyword
        if side_input in ["buy", "long"]:
            entry_side = "BUY"
            exit_side = "SELL"
        elif side_input in ["sell", "short"]:
            entry_side = "SELL"
            exit_side = "BUY"
        else:
            return JsonResponse({"error": f"Invalid side '{side_input}'"}, status=400)

        # Optional: set leverage automatically (10x default)
        try:
            client.futures_change_leverage(symbol=symbol, leverage=10)
        except Exception:
            pass  # ignore if already set

        # --- Create MARKET entry order ---
        entry_order = client.futures_create_order(
            symbol=symbol,
            side=entry_side,
            type="MARKET",
            quantity=size
        )

        # --- Create Take Profit ---
        client.futures_create_order(
            symbol=symbol,
            side=exit_side,
            type="TAKE_PROFIT_MARKET",
            stopPrice=tp,
            closePosition=True
        )

        # --- Create Stop Loss ---
        client.futures_create_order(
            symbol=symbol,
            side=exit_side,
            type="STOP_MARKET",
            stopPrice=sl,
            closePosition=True
        )

        return JsonResponse({
            "status": "ok",
            "symbol": symbol,
            "side": entry_side,
            "size": size,
            "tp": tp,
            "sl": sl,
            "entry_order": entry_order
        })

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
