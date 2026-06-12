import os

from dotenv import load_dotenv
from binance.client import Client

load_dotenv()


class BinanceFuturesClient:

    def __init__(self):

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_SECRET_KEY")

        if not api_key or not api_secret:
            raise Exception(
                "API credentials missing in .env"
            )

        self.client = Client(
            api_key,
            api_secret
        )

        # Binance Futures Testnet URL
        self.client.FUTURES_URL = (
            "https://testnet.binancefuture.com/fapi"
        )

    def get_client(self):
        return self.client

    def get_current_price(self, symbol):
        """
        Get current mark price for symbol.
        Example: BTCUSDT
        """

        try:

            response = self.client.futures_mark_price(
                symbol=symbol.upper()
            )

            return float(
                response["markPrice"]
            )

        except Exception as e:

            raise Exception(
                f"Failed to fetch current price: {str(e)}"
            )

    def get_account_balance(self):
        """
        Get Futures account balance.
        """

        try:

            return self.client.futures_account_balance()

        except Exception as e:

            raise Exception(
                f"Failed to fetch account balance: {str(e)}"
            )

    def get_exchange_info(self):
        """
        Get exchange information.
        """

        try:

            return self.client.futures_exchange_info()

        except Exception as e:

            raise Exception(
                f"Failed to fetch exchange info: {str(e)}"
            )