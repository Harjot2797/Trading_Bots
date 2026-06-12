from binance.exceptions import BinanceAPIException


class OrderManager:

    def __init__(
        self,
        client,
        logger
    ):
        self.client = client
        self.logger = logger

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        try:

            self.logger.info(
                f"MARKET REQUEST | "
                f"{symbol} {side} {quantity}"
            )

            response = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side,
                type="MARKET",
                quantity=quantity
            )

            self.logger.info(response)

            return response

        except BinanceAPIException as e:

            self.logger.error(str(e))
            raise

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        try:

            self.logger.info(
                f"LIMIT REQUEST | "
                f"{symbol} {side} "
                f"{quantity} @ {price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            self.logger.info(response)

            return response

        except BinanceAPIException as e:

            self.logger.error(str(e))
            raise