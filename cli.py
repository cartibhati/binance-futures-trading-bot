import argparse
import logging
from bot.orders import (
    place_market_order,
    place_limit_order,
    place_stop_market_order
)
from bot.validators import validate
from bot.logging import setup_logging

# Setup logging
setup_logging()

parser = argparse.ArgumentParser(description="Trading Bot CLI")

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    validate(args.symbol, args.side, args.type, args.quantity, args.price)

    print("\n📊 Order Summary")
    print("-" * 30)
    print(f"Symbol   : {args.symbol}")
    print(f"Side     : {args.side}")
    print(f"Type     : {args.type}")
    print(f"Quantity : {args.quantity}")
    if args.price:
        print(f"Price    : {args.price}")

    print("\n🚀 Executing order...\n")

    if args.type == "MARKET":
        order = place_market_order(args.symbol, args.side, args.quantity)

    elif args.type == "LIMIT":
        order = place_limit_order(args.symbol, args.side, args.quantity, args.price)

    elif args.type == "STOP_MARKET":
        order = place_stop_market_order(args.symbol, args.side, args.quantity, args.price)

    else:
        raise ValueError("Invalid order type")

    print("✅ Order Result")
    print("-" * 30)
    print(f"Order ID       : {order.get('orderId')}")
    print(f"Status         : {order.get('status')}")
    print(f"Executed Qty   : {order.get('executedQty')}")
    print(f"Avg Price      : {order.get('avgPrice')}")

    logging.info(f"Final order output: {order}")

except Exception as e:
    print("\n❌ Error:", e)
    logging.error(f"Error occurred: {str(e)}")