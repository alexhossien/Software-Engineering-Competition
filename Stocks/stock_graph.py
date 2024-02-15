import aiohttp
import asyncio
import matplotlib.pyplot as plt
import numpy as np

class graph:
    """Class for creating graphs for stock prices."""

    # TODO Change key to real key in production code
    # __api_key = 'I1ZPGZT3TBFALW8H'
    __api_key = 'demo'

    async def update(self, symbol: str) -> plt.Figure:
        """Update graph for specified ticker symbol."""
        try:
            url = f'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=1min&apikey={self.__api_key}'
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    r = await response.json()
                    dates = [date for date in r['Time Series (1min)']]
                    dates.reverse()
                    dates = np.array(dates)
                    prices = []
                    for date in dates:
                        prices.append(float(r['Time Series (1min)'][date]['4. close']))
                    prices = np.array(prices)
                    fig, ax = plt.subplots()
                    colour = 'g' if float(r['Time Series (1min)'][dates[-1]]['4. close']) > float(r['Time Series (1min)'][dates[-2]]['4. close']) else 'r'
                    ax.plot(dates, prices, color=colour)
                    ax.xaxis.set_visible(False)
                    return fig
        except aiohttp.ClientError as e:
            print(f"Aiohttp client error: {e}")
        except asyncio.TimeoutError as e:
            print(f"Timeout error: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")

# TODO Remove code below from production code

async def test(symbol: str):
    graphtest = graph()
    updatedgraph = await graphtest.update(symbol)
    plt.show()

if __name__ == "__main__":
    asyncio.run(test('IBM'))