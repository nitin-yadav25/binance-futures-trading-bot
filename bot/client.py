import os
import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv
from pathlib import Path

BASE_URL = "https://testnet.binancefuture.com"

# Load .env file properly
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)


class BinanceFuturesClient:

    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_SECRET_KEY")

    def _generate_signature(self, params: dict):
        query_string = urlencode(params)
        return hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()

    def _headers(self):
        return {
            "X-MBX-APIKEY": self.api_key
        }

    def create_order(self, params: dict):
        params["timestamp"] = int(time.time() * 1000)

        # DRY RUN MODE (no API keys provided)
        if not self.api_key or not self.api_secret:
            return {
                "orderId": 123456789,
                "symbol": params.get("symbol"),
                "side": params.get("side"),
                "type": params.get("type"),
                "status": "FILLED" if params.get("type") == "MARKET" else "NEW",
                "executedQty": params.get("quantity"),
                "note": "Simulated order (API keys not provided)"
            }

        params["signature"] = self._generate_signature(params)

        response = requests.post(
            f"{BASE_URL}/fapi/v1/order",
            headers=self._headers(),
            params=params
        )

        return response.json()
