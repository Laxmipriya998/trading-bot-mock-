import random
import time


class MockBinanceClient:

    def create_order(self, symbol, side, order_type, quantity, price=None):

        order_id = random.randint(1000000,9999999)

        timestamp = int(time.time() * 1000)

        if order_type == "MARKET":

            avg_price = round(random.uniform(60000,65000),2)

            status = "FILLED"

            executed_qty = quantity

        else:

            avg_price = price

            status = "NEW"

            executed_qty = 0

        response = {

            "symbol": symbol,
            "side": side,
            "type": order_type,
            "orderId": order_id,
            "status": status,
            "executedQty": executed_qty,
            "avgPrice": avg_price,
            "timestamp": timestamp

        }

        return response