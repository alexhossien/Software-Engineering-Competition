"""Obtains current stock information"""
import time
import asyncio
import aiohttp
from Models.viewedModel import viewedModel

class CurrentInfo(viewedModel):
    """Class for obtaining current stock information."""
    __api_key = 'I1ZPGZT3TBFALW8H'
    __cache = {}
    __cache_expiry = 60 * 60

    async def update(self, session: aiohttp.ClientSession,  symbol: str) -> None:
        """Update the current stock information for the specified ticker symbol. 
        Use the accessor methods, get_open, get_high, etc. to obtain the data retrieve"""
        try:
            # if cache not expired, retrieve from cache
            if (symbol in self.__cache and
                self.__cache_expiry + self.__cache[symbol]['timestamp'] > time.time()):
                return
            # update the cache
            async with session.get('https://www.alphavantage.co/'
                                    + 'query?function=GLOBAL_QUOTE'
                                    + f'&symbol={symbol}&apikey={self.__api_key}') as response:
                Resjs = await response.json()
                if response.status == 200:
                    self.__cache[symbol] = {'data':Resjs.get('Global Quote',{}),
                                        'timestamp':time.time()} # data + timestamp added to cache 
                    return
                if response.status == 429:
                    print("API request limit reached")
                    return
                print(f'Error requesting data: {response.status}')
        except aiohttp.ClientError as e:
            print(f"Aiohttp client error: {e}")
        except asyncio.TimeoutError as e:
            print(f"Timeout error: {e}")
        except ValueError as e:
            print(f"data error, {e}")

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
        except (ValueError, TypeError):
            print(f"Error retrieving change percent for {symbol}")
            return 0.0
