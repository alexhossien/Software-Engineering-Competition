import aiohttp
import asyncio
class current_info:
    """Class for obtaining current stock information."""

    # TODO Change key to real key in production code
    # __api_key = 'I1ZPGZT3TBFALW8H'
    __api_key = 'demo'
    __data = {}

    async def update(self, symbol: str) -> None:
        """Update the current stock information for the specified ticker symbol."""

        try:
            url = f'https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey={self.__api_key}'
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    r = await response.json()
                    newData = self.__data
                    newData[symbol] = r['Global Quote']
                    self.__data = newData
        except aiohttp.ClientError as e:
            print(f"Aiohttp client error: {e}")
        except asyncio.TimeoutError as e:
            print(f"Timeout error: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")

    def getCurrentOpen(self, symbol: str) -> float:
        """Get the current opening price for the specified ticker symbol."""
        return float(self.__data[symbol]['02. open'])
    
    def getCurrentHigh(self, symbol: str) -> float:
        """Get the current high price for the specified ticker symbol."""
        return float(self.__data[symbol]['03. high'])
    
    def getCurrentLow(self, symbol: str) -> float:
        """Get the current low price for the specified ticker symbol."""
        return float(self.__data[symbol]['04. low'])

    def getCurrentPrice(self, symbol: str) -> float:
        """Get the current price for the specified ticker symbol."""
        return float(self.__data[symbol]['05. price'])
    
    def getCurrentVolume(self, symbol: str) -> int:
        """Get the current trading volume for the specified ticker symbol."""
        return int(self.__data[symbol]['06. volume'])
    
    def getCurrentLatestTradingDay(self, symbol: str) -> str:
        """Get the current latest trading day for the specified ticker symbol."""
        return self.__data[symbol]['07. latest trading day']
    
    def getCurrentPreviousClose(self, symbol: str) -> float:
        """Get the current previous closing price for the specified ticker symbol."""
        return float(self.__data[symbol]['08. previous close'])
    
    def getCurrentChange(self, symbol: str) -> float:
        """Get the current nominal change from previous close for the specified ticker symbol."""
        return float(self.__data[symbol]['09. change'])
    
    def getCurrentChangePercent(self, symbol: str) -> float:
        """Get the current percentage change from previous close for the specified ticker symbol."""
        return float(self.__data[symbol]['10. change percent'])
    
# TODO Remove from production code

def test(symbol: str):
    currentInfo = current_info()
    asyncio.run(currentInfo.update(symbol))
    print(currentInfo.getCurrentPrice(symbol))

if __name__ == '__main__':
    test('IBM')