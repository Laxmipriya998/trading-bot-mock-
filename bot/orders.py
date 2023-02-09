from bot.client import MockBinanceClient


class OrderService:

    def __init__(self, logger):

        self.client = MockBinanceClient()

        self.logger = logger


    def place_order(self, symbol, side, order_type, quantity, price=None):

        request_data = {

            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "price": price

        }

        self.logger.info(f"Order Request: {request_data}")

        response = self.client.create_order(

            symbol,
            side,
            order_type,
            quantity,
            price

        )

        self.logger.info(f"Order Response: {response}")

        return response