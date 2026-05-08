# Binance Futures REST API client with HMAC signing and error handling
import hashlib
import hmac
import time
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests

from .logging_config import get_logger

logger = get_logger("client")

BASE_URL = "https://testnet.binancefuture.com"


class BinanceClient:
    def __init__(self, api_key: str, api_secret: str, base_url: str = BASE_URL):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded",
        })
        logger.info("BinanceClient initialised (base_url=%s)", self.base_url)

    def _sign(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    def _request(self, method: str, endpoint: str, params: Optional[Dict] = None, signed: bool = True) -> Dict:
        url = f"{self.base_url}{endpoint}"
        params = params or {}

        if signed:
            params = self._sign(params)

        logger.debug(
            "→ %s %s | params: %s",
            method.upper(), endpoint,
            {k: v for k, v in params.items() if k != "signature"}
        )

        try:
            if method == "GET":
                response = self.session.get(url, params=params)
            else:
                response = self.session.post(url, data=params)

            response.raise_for_status()
            data = response.json()
            logger.debug("← %s %s | status: %s | response: %s", method.upper(), endpoint, response.status_code, data)
            return data

        except requests.exceptions.HTTPError as e:
            try:
                error_body = e.response.json()
            except Exception:
                error_body = e.response.text
            logger.error("HTTP error on %s %s | status: %s | body: %s", method.upper(), endpoint, e.response.status_code, error_body)
            raise RuntimeError(f"Binance API error {e.response.status_code}: {error_body}") from e

        except requests.exceptions.ConnectionError as e:
            logger.error("Network connection error: %s", e)
            raise RuntimeError(f"Network error — could not reach {self.base_url}") from e

        except requests.exceptions.Timeout as e:
            logger.error("Request timed out: %s", e)
            raise RuntimeError("Request timed out.") from e

    def get_server_time(self) -> Dict:
        return self._request("GET", "/fapi/v1/time", signed=False)

    def get_account_info(self) -> Dict:
        return self._request("GET", "/fapi/v2/account")

    def place_order(self, **kwargs) -> Dict:
        return self._request("POST", "/fapi/v1/order", params=kwargs)