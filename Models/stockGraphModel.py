import aiohttp
import asyncio
import matplotlib.pyplot as plt
import matplotlib.dates as mpl_dates
import time
from Models.viewedModel import viewedModel

class StockGraph(viewedModel):
    """Class for creating graphs for stock prices."""

    __api_key = 'I1ZPGZT3TBFALW8H'
    __cache = {}
    __cache_expiry = __interval =  60 * 5

    def __init__(self):
        super().__init__()

    async def update(self, symbol: str) -> plt.Figure:
        try:
            # if cache not expired, retrieve from cache
            if symbol in self.__cache and self.__cache[symbol]['timestamp'] + self.__cache_expiry > time.time():
                return self.__cache[symbol]['figure']
            # update the cache
            url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={self.__api_key}'
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    r = await response.json()

            data = r['Time Series (Daily)']

            dates = [mpl_dates.datestr2num(date) for date in data.keys()]
            open_prices = [float(data[date]['1. open']) for date in data.keys()]
            close_prices = [float(data[date]['4. close']) for date in data.keys()]
            high_prices = [float(data[date]['2. high']) for date in data.keys()]
            low_prices = [float(data[date]['3. low']) for date in data.keys()]

            fig, ax = plt.subplots()

            for i in range(30):
                if close_prices[i] >= open_prices[i]: # green if rising, red if falling
                    ax.plot([dates[i], dates[i]], [low_prices[i], high_prices[i]], color='green', linewidth=0.5) # line for high and low prices
                    ax.plot([dates[i], dates[i]], [open_prices[i], close_prices[i]], color='green', linewidth=5) # line for open and close prices
                else:
                    ax.plot([dates[i], dates[i]], [low_prices[i], high_prices[i]], color='red', linewidth=0.5) # line for high and low prices
                    ax.plot([dates[i], dates[i]], [open_prices[i], close_prices[i]], color='red', linewidth=5) # line for open and close prices

            # Hide the x-axis
            ax.xaxis.set_visible(False)

            self.__cache[symbol] = {'figure': fig, 'timestamp': time.time()}
            return fig

        except aiohttp.ClientError as e:
            print(f"Aiohttp client error: {e}")
        except asyncio.TimeoutError as e:
            print(f"Timeout error: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")

    async def update_loop(self, symbols: list[str]):
        """Periodically update the cached data for the specified list of symbols."""
        while True:
            for symbol in symbols:
                await self.update(symbol)
            await asyncio.sleep(self.__interval)
