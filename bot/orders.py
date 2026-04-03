from bot.client import get_client
import logging


def place_market_order(symbol, side, quantity):
    client = get_client()

    logging.info(f"Placing MARKET order: {symbol} {side} {quantity}")

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )

    order_details = client.futures_get_order(
        symbol=symbol,
        orderId=order["orderId"]
    )

    logging.info(f"Order response: {order_details}")

    return order_details


def place_limit_order(symbol, side, quantity, price):
    client = get_client()

    logging.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )

    logging.info(f"Order response: {order}")

    return order


# 🔥 BONUS FEATURE
def place_stop_market_order(symbol, side, quantity, stop_price):
    client = get_client()

    logging.info(f"Placing STOP_MARKET order: {symbol} {side} {quantity} @ {stop_price}")

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="STOP_MARKET",
        stopPrice=stop_price,
        quantity=quantity
    )

    logging.info(f"Order response: {order}")

    return order