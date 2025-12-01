"""Obtains current stock information"""
import json
import time
import asyncio
import os
import aiohttp
from Models.viewedModel import viewedModel


class CurrentInfo(viewedModel):
    """Class for obtaining current stock information."""
    # API key is loaded from environment; defaults to 'demo' for safety in development.
    __api_key = os.getenv("ALPHAVANTAGE_API_KEY", "demo")
    __cache_file = 'info_cache.json'
    __cache_expiry = 60 * 15

    def __init__(self):
        super().__init__()
        try:
            with open(self.__cache_file, 'r', encoding='utf-8') as f:
                self.__cache = json.load(f)
        except FileNotFoundError:
            self.__cache = {}

    async def update(self, session: aiohttp.ClientSession, symbol: str) -> None:
        """Update the current stock information for the specified ticker symbol."""
        try:
            if (symbol in self.__cache and
                    self.__cache_expiry + self.__cache[symbol]['timestamp'] > time.time()):
                return

            async with session.get('https://www.alphavantage.co/'
                                   + 'query?function=GLOBAL_QUOTE'
                                   + f'&symbol={symbol}&apikey={self.__api_key}') as response:
                rsJson = await response.json()
                if response.status == 200:
                    self.__cache[symbol] = {'data': rsJson.get('Global Quote', {}),
                                            'timestamp': time.time()}
                    self._save_cache()
                elif response.status == 429:
                    print("API request limit reached")
                else:
                    print(f'Error requesting data: {response.status}')
        except aiohttp.ClientError as e:
            print(f"Aiohttp client error: {e}")
        except asyncio.TimeoutError as e:
            print(f"Timeout error: {e}")
        except ValueError as e:
            print(f"Data error: {e}")


    def _save_cache(self):
        """Save cache to JSON file."""
        try:
            with open(self.__cache_file, 'w', encoding='utf-8') as f:
                json.dump(self.__cache, f)
        except Exception as e:
            print(f"Error saving cache to file: {e}")

    def get_open(self, symbol: str) -> float:
        """Get the current opening price for the specified ticker symbol."""
        try:
            return float(self.__cache.get(symbol, {}).get('data', {}).get('02. open', 0.0))
        except (ValueError, TypeError):
            print(f"Error retrieving opening price for {symbol}")
            return 0.0

    def get_high(self, symbol: str) -> float:
        """Get the current high price for the specified ticker symbol."""
        try:
            return float(self.__cache.get(symbol, {}).get('data', {}).get('03. high', 0.0))
        except (ValueError, TypeError):
            print(f"Error retrieving high price for {symbol}")
            return 0.0

    def get_low(self, symbol: str) -> float:
        """Get the current low price for the specified ticker symbol."""
        try:
            return float(self.__cache.get(symbol, {}).get('data', {}).get('04. low', 0.0))
        except (ValueError, TypeError):
            print(f"Error retrieving low price for {symbol}")
            return 0.0

    def get_price(self, symbol: str) -> float:
        """Get the current price for the specified ticker symbol."""
        try:
            return float(self.__cache.get(symbol, {}).get('data', {}).get('05. price', 0.0))
        except (ValueError, TypeError):
            print(f"Error retrieving price for {symbol}")
            return 0.0

    def get_volume(self, symbol: str) -> int:
        """Get the current trading volume for the specified ticker symbol."""
        try:
            return int(self.__cache.get(symbol, {}).get('data', {}).get('06. volume', 0.0))
        except (ValueError, TypeError):
            print(f"Error retrieving volume for {symbol}")
            return 0

    def get_previous_close(self, symbol: str) -> float:
        """Get the current previous closing price for the specified ticker symbol."""
        try:
            return float(self.__cache.get(symbol, {}).get('data', {}).get('08. previous close', 0.0))
        except (ValueError, TypeError):
            print(f"Error retrieving previous close price for {symbol}")
            return 0.0

    def get_change(self, symbol: str) -> float:
        """Get the current nominal change from previous close for the specified ticker symbol."""
        try:
            return float(self.__cache.get(symbol, {}).get('data', {}).get('09. change', 0.0))
        except (ValueError, TypeError):
            print(f"Error retrieving change for {symbol}")
            return 0.0

    def get_change_percent(self, symbol: str) -> float:
        """Get the current percentage change from previous close for the specified ticker symbol."""
        try:
            return float(self.__cache.get(symbol, {}).get('data', {}).get('10. change percent', 0.0).rstrip('%'))
        except (AttributeError, ValueError, TypeError):
            print(f"Error retrieving change percent for {symbol}")
            return 0.0
