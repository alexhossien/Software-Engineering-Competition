import aiohttp
import asyncio
import matplotlib.pyplot as plt
import matplotlib.dates as mpl_dates
import numpy as np
import time
import cProfile

from viewedModel import viewedModel

class StockGraph(viewedModel):
    """Class for creating graphs for stock prices."""

    __api_key = 'I1ZPGZT3TBFALW8H'
    __cache = {}
    __cache_expiry = __interval =  60 * 5

    def __init__(self):
        super().__init__()

    async def update(self, symbol: str) -> plt.Figure:
        try:
            if symbol in self.__cache and self.__cache[symbol]['timestamp'] + self.__cache_expiry > time.time():
                return self.__cache[symbol]['figure']

            url = f'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=5min&apikey={self.__api_key}'
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    r = await response.json()

            data = r['Time Series (5min)']

            dates = [mpl_dates.datestr2num(date) for date in data.keys()]
            open_prices = [float(data[date]['1. open']) for date in data.keys()]
            close_prices = [float(data[date]['4. close']) for date in data.keys()]
            high_prices = [float(data[date]['2. high']) for date in data.keys()]
            low_prices = [float(data[date]['3. low']) for date in data.keys()]

            fig, ax = plt.subplots()

            for i in range(30):
                if close_prices[i] >= open_prices[i]:
                    ax.plot([dates[i], dates[i]], [low_prices[i], high_prices[i]], color='green', linewidth=0.5)
                    ax.plot([dates[i], dates[i]], [open_prices[i], close_prices[i]], color='green', linewidth=5)
                else:
                    ax.plot([dates[i], dates[i]], [low_prices[i], high_prices[i]], color='red', linewidth=0.5)
                    ax.plot([dates[i], dates[i]], [open_prices[i], close_prices[i]], color='red', linewidth=5)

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

# TODO Remove code below from production code

async def test_graph():
    # Create an instance of the graph class
    graph_instance = StockGraph()

    # Define symbols you want to test
    symbols = ['AAPL', 'GOOGL', 'MSFT']

    # Run the update loop for the given symbols
    asyncio.create_task(graph_instance.update_loop(symbols))

    # Sleep to allow initial data retrieval
    await asyncio.sleep(2)

    #update and display graphs
    try:
        for symbol in symbols:
            # Update the graph for the symbol
            fig = await graph_instance.update(symbol)

            # Display the graph
            if fig:
                plt.show()
            else:
                print(f"No data available for {symbol}")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    cProfile.run('asyncio.run(test_graph())', sort='cumulative')
