import aiohttp
import asyncio
import matplotlib.pyplot as plt
import numpy as np
import time

class graph:
    """Class for creating graphs for stock prices."""

    __api_key = 'I1ZPGZT3TBFALW8H'
    __cache = {}
    __cache_expiry = __interval =  60 * 5

    async def update(self, symbol: str) -> plt.Figure:
        """Update graph for specified ticker symbol."""
        try:
            if symbol in self.__cache and self.__cache[symbol]['timestamp'] + self.__cache_expiry > time.time():
                return self.__cache[symbol]['figure']
            url = f'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=5min&apikey={self.__api_key}'
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    r = await response.json()
                    dates = [date for date in r['Time Series (5min)']]
                    dates.reverse()
                    dates = np.array(dates)
                    prices = []
                    for date in dates:
                        prices.append(float(r['Time Series (5min)'][date]['4. close']))
                    prices = np.array(prices)
                    fig, ax = plt.subplots()
                    colour = 'g' if float(r['Time Series (5min)'][dates[-1]]['4. close']) > float(r['Time Series (5min)'][dates[-2]]['4. close']) else 'r'
                    ax.plot(dates, prices, color=colour)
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
    graph_instance = graph()

    # Define symbols you want to test
    symbols = ['AAPL', 'GOOGL', 'MSFT']

    # Run the update loop for the given symbols
    asyncio.create_task(graph_instance.update_loop(symbols))

    # Sleep to allow initial data retrieval
    await asyncio.sleep(10)

    # Continuously update and display graphs
    while True:
        try:
            for symbol in symbols:
                # Update the graph for the symbol
                fig = await graph_instance.update(symbol)

                # Display the graph
                if fig:
                    plt.show()
                else:
                    print(f"No data available for {symbol}")

            # Sleep before the next update
            await asyncio.sleep(300)  # 5 minutes
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(test_graph())

