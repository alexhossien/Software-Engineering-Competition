import time
import asyncio
import aiohttp
import matplotlib.pyplot as plt
import mplfinance as mpf
import pandas as pd

from Models.viewedModel import viewedModel

class StockGraph(viewedModel):
    """Class for creating graphs for stock prices."""
    __api_key = 'I1ZPGZT3TBFALW8H'
    __cache = {}
    __cache_expiry = 60 * 60 * 24  # chose 1 day for graphs since the daily values are used

    async def update(self, session: aiohttp.ClientSession, symbol: str, predicted_price: dict):
        """Updates the graph for a given ticker symbol"""
        try:
            if symbol in self.__cache and self.__cache.get(symbol, {}).get('timestamp', 0) + self.__cache_expiry > time.time():
                return

            async with session.get('https://www.alphavantage.co/' + 'query?function=TIME_SERIES_DAILY&' + f'symbol={symbol}&apikey={self.__api_key}') as response:
                if response.status == 200:
                    Rsjson = await response.json()
                    data = Rsjson.get('Time Series (Daily)', {})
                    ohlc = [[date, float(data[date]['1. open']), float(data[date]['2. high']), float(data[date]['3. low']), float(data[date]['4. close'])] for date in data.keys()]
                    
                    ohlc.reverse()

                    ohlc.append([pd.to_datetime(ohlc[-1][0])+pd.Timedelta(days=1), predicted_price['predicted_open'], 
                                 predicted_price['predicted_high'], predicted_price['predicted_low'], predicted_price['predicted_close']])

                    df = pd.DataFrame(ohlc, columns=['Date', 'Open', 'High', 'Low', 'Close'])
                    df['Date'] = pd.to_datetime(df['Date'])
                    df.set_index('Date', inplace=True)

                    fig, ax = plt.subplots(figsize=(6, 3))
                    fig.subplots_adjust(left=0.014, right=0.888, top=0.89, bottom=0.348, hspace=0.2, wspace=0.2)
                    bg_color = '#edf2fb'
                    fig.patch.set_facecolor(bg_color)
                    ax.set_facecolor(bg_color)
                    mpf.plot(df, type='candle', ax=ax, style='charles')
                    ax.grid(True, which='both', linestyle='--', linewidth=0.5)
                    label_x = pd.to_datetime(ohlc[-1][0])
                    label_y = (predicted_price['predicted_open'] + predicted_price['predicted_close']) / 2
                    ax.text(label_x, label_y, 'Prediction', color='black', fontsize=8, rotation=270, ha='left', va='center')

                    self.__cache[symbol] = {'figure': fig, 'timestamp': time.time()}
                elif response.status == 429:
                    print('API request limit reached')
                else:
                    print(f'Error requesting data: {response.status}')
        except aiohttp.ClientError as e:
            print(f"Aiohttp client error: {e}")
        except asyncio.TimeoutError as e:
            print(f"Timeout error: {e}")
        except (ValueError, IndexError) as e:
            print(f"Error processing data: {e}")

    def get_graph(self, symbol):
        """Returns the graph for requested symbol"""
        try:
            return self.__cache.get(symbol, {}).get('figure', plt.figure())
        except Exception as e:
            print(f"Error retrieving graph: {e}")
            return plt.figure()