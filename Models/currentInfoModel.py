import aiohttp
import asyncio
import time
import cProfile

from viewedModel import viewedModel

class CurrentInfo(viewedModel):
    """Class for obtaining current stock information."""

    # TODO Change key to real key in production code
    __api_key = 'I1ZPGZT3TBFALW8H'
    __cache = {}
    __cache_expiry = __interval = 60 * 5

    def __init__(self):
        super().__init__()

    async def update(self, symbol: str) -> None:
        """Update the current stock information for the specified ticker symbol."""
        try:
            # if cache not expired, retrieve from cache
            if symbol in self.__cache and self.__cache_expiry + self.__cache[symbol]['timestamp'] > time.time():
                return
            # Update the cache
            url = f'https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey={self.__api_key}'
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    r = await response.json()
                    newData = self.__cache
                    newData[symbol] = {'data':r['Global Quote'],'timestamp':time.time()}
                    self.__cache = newData
        except aiohttp.ClientError as e:
            print(f"Aiohttp client error: {e}")
        except asyncio.TimeoutError as e:
            print(f"Timeout error: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")

    async def update_loop(self, symbols: list[str]) -> None:
        """Update the current stock information for the specified list of ticker symbols every 5 minutes."""
        try:
            while True:
                for symbol in symbols:
                    await self.update(symbol)
                await asyncio.sleep(self.__interval)
        except Exception as e:
            print(f'Error occurred while updating information: {e}')

    def getOpen(self, symbol: str) -> float:
        """Get the current opening price for the specified ticker symbol."""
        return float(self.__cache[symbol]['data']['02. open'])
    
    def getHigh(self, symbol: str) -> float:
        """Get the current high price for the specified ticker symbol."""
        return float(self.__cache[symbol]['data']['03. high'])
    
    def getLow(self, symbol: str) -> float:
        """Get the current low price for the specified ticker symbol."""
        return float(self.__cache[symbol]['data']['04. low'])

    def getPrice(self, symbol: str) -> float:
        """Get the current price for the specified ticker symbol."""
        return float(self.__cache[symbol]['data']['05. price'])
    
    def getVolume(self, symbol: str) -> int:
        """Get the current trading volume for the specified ticker symbol."""
        return int(self.__cache[symbol]['data']['06. volume'])
    
    def getLatestTradingDay(self, symbol: str) -> str:
        """Get the current latest trading day for the specified ticker symbol."""
        return self.__cache[symbol]['data']['07. latest trading day']
    
    def getPreviousClose(self, symbol: str) -> float:
        """Get the current previous closing price for the specified ticker symbol."""
        return float(self.__cache[symbol]['data']['08. previous close'])
    
    def getChange(self, symbol: str) -> float:
        """Get the current nominal change from previous close for the specified ticker symbol."""
        return float(self.__cache[symbol]['data']['09. change'])
    
    def getChangePercent(self, symbol: str) -> float:
        """Get the current percentage change from previous close for the specified ticker symbol."""
        return float(self.__cache[symbol]['data']['10. change percent'][:-1])
    
# TODO Remove from production code

async def test_current_info():
    # Create an instance of the current_info class
    stock_info = CurrentInfo()
    
    # Add symbols you want to test
    symbols = ['AAPL', 'GOOGL', 'MSFT']

    # Run the update loop for the given symbols
    asyncio.create_task(stock_info.update_loop(symbols))

    # Sleep to allow initial data retrieval
    await asyncio.sleep(2)

    # Test getting various data points
    for symbol in symbols:
        print(f"Symbol: {symbol}")
        print(f"Open: {stock_info.getOpen(symbol)}")
        print(f"High: {stock_info.getHigh(symbol)}")
        print(f"Low: {stock_info.getLow(symbol)}")
        print(f"Price: {stock_info.getPrice(symbol)}")
        print(f"Volume: {stock_info.getVolume(symbol)}")
        print(f"Latest Trading Day: {stock_info.getLatestTradingDay(symbol)}")
        print(f"Previous Close: {stock_info.getPreviousClose(symbol)}")
        print(f"Change: {stock_info.getChange(symbol)}")
        print(f"Change Percent: {stock_info.getChangePercent(symbol)}")
        print()

if __name__ == "__main__":
    # Create a profile object
    profiler = cProfile.Profile()

    # Enable profiling
    profiler.enable()

    # Run the code
    asyncio.run(test_current_info())

    # Disable profiling
    profiler.disable()

    # Print the profiling results
    profiler.print_stats()
