# Order placement logic for MARKET and LIMIT order types
from decimal import Decimal
from typing import Optional

from .client import BinanceClient
from .logging_config import get_logger
from .validators import validate_order_params

logger = get_logger("orders")


def _format_decimal(value: Decimal) -> str:
    return f"{value:.8f}".rstrip("0").rstrip(".")


from decimal import Decimal
from typing import Optional

from .client import BinanceClient
from .logging_config import get_logger
from .validators import validate_order_params

logger = get_logger("orders")


def _fmt(value: Decimal) -> str:
    return f"{value:.8f}".rstrip("0").rstrip(".")


def place_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None,
    time_in_force: str = "GTC",
) -> dict:
    params = validate_order_params(symbol, side, order_type, quantity, price, stop_price)

    payload: dict = {
        "symbol":   params["symbol"],
        "side":     params["side"],
        "type":     params["order_type"],
        "quantity": _fmt(params["quantity"]),
    }

    if params["order_type"] == "LIMIT":
        payload["price"] = _fmt(params["price"])
        payload["timeInForce"] = time_in_force

    if params["order_type"] == "STOP":
        payload["stopPrice"] = _fmt(params["stop_price"])
        payload["price"] = _fmt(params["stop_price"])
        payload["timeInForce"] = time_in_force

    logger.info(
        "Placing order → symbol=%s side=%s type=%s qty=%s%s",
        payload["symbol"], payload["side"], payload["type"], payload["quantity"],
        f" price={payload.get('price', '')}" if "price" in payload else "",
    )

    response = client.place_order(**payload)

    logger.info(
        "Order placed ✓ → orderId=%s status=%s executedQty=%s avgPrice=%s",
        response.get("orderId"), response.get("status"),
        response.get("executedQty"), response.get("avgPrice"),
    )

    return response