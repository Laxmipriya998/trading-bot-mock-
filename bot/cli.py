import argparse

from bot.validators import *
from bot.logging_config import get_logger
from bot.orders import OrderService


def main():

    parser = argparse.ArgumentParser(
        description="Mock Binance Futures Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    logger = get_logger()

    try:

        symbol = validate_symbol(args.symbol)

        side = validate_side(args.side)

        order_type = validate_order_type(args.type)

        quantity = validate_quantity(args.quantity)

        price = validate_price(args.price, order_type)

        service = OrderService(logger)

        response = service.place_order(

            symbol,
            side,
            order_type,
            quantity,
            price

        )

        print("\nORDER REQUEST SUMMARY")

        print("---------------------")

        print("Symbol:", symbol)

        print("Side:", side)

        print("Type:", order_type)

        print("Quantity:", quantity)

        if price:
            print("Price:", price)

        print("\nORDER RESPONSE")

        print("----------------")

        print("Order ID:", response["orderId"])

        print("Status:", response["status"])

        print("Executed Qty:", response["executedQty"])

        print("Average Price:", response["avgPrice"])


        print("\nOrder processed successfully")


    except Exception as e:

        logger.error(str(e))

        print("Error:", str(e))


if __name__ == "__main__":

    main()