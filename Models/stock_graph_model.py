"""Plots time series graph for a stocks"""
import time
import asyncio
import aiohttp

import matplotlib.pyplot as plt
import matplotlib.dates as mpl_dates

from Models.viewedModel import viewedModel

class StockGraph(viewedModel):
    """Class for creating graphs for stock prices."""
    __api_key = 'I1ZPGZT3TBFALW8H'
    __cache = {}
    __cache_expiry = 60 * 60 * 24 # chose 1 day for graphs since the daily values are used

    async def update(self, session: aiohttp.ClientSession,  symbol: str, predicted_price: dict):
        """Updates the graph for a given ticker symbol"""
        
        try:
            # if cache not expired, retrieve from cache
            if (symbol in self.__cache and
                self.__cache.get(symbol, {}).get('timestamp', 0)
                + self.__cache_expiry > time.time()):
                return
            # update the cache
            async with session.get('https://www.alphavantage.co/'
                                   + 'query?function=TIME_SERIES_DAILY&'
                                   + f'symbol={symbol}&apikey={self.__api_key}') as response:
                Rsjson = await response.json()
                if response.status == 200:
                    data = Rsjson.get('Time Series (Daily)',{})
                    dates = [mpl_dates.datestr2num(date) for date in data.keys()]
                    open_prices = [float(data.get(date, {}).get('1. open', 0.0))
                                   for date in data.keys()]
                    close_prices = [float(data.get(date, {}).get('4. close', 0.0))
                                    for date in data.keys()]
                    high_prices = [float(data.get(date).get('2. high', 0.0))
                                   for date in data.keys()]
                    low_prices = [float(data.get(date).get('3. low', 0.0))
                                  for date in data.keys()]
                    fig, ax = plt.subplots(figsize=(5, 3))
                    for i in range(30):
                        if close_prices[i] >= open_prices[i]: # green if rising, red if falling
                            # line for high and low prices
                            ax.plot([dates[i], dates[i]],
                                    [low_prices[i], high_prices[i]],
                                    color='green', linewidth=0.5)
                            # line for open and close prices
                            ax.plot([dates[i], dates[i]],
                                    [open_prices[i], close_prices[i]],
                                    color='green', linewidth=5)
                        else:
                            # line for high and low prices
                            ax.plot([dates[i], dates[i]],
                                    [low_prices[i], high_prices[i]],
                                    color='red', linewidth=0.5)
                            # line for open and close prices
                            ax.plot([dates[i], dates[i]],
                                    [open_prices[i], close_prices[i]],
                                    color='red', linewidth=5)
                    
                    predicted_open = predicted_price['predicted_open']
                    predicted_close = predicted_price['predicted_close']

                    # Plot predicted prices
                    last_date = mpl_dates.datestr2num(sorted(data.keys())[-1])  # Last available date
                    next_day_date = last_date + 1  # Add one day to get the next day's date
                    ax.plot([next_day_date, next_day_date],
                            [predicted_open, predicted_close],  # Predicted open and close prices
                            color='blue', linewidth=0.5)
                    if predicted_close >= close_prices[-1]:
                        prediction_color = 'green'
                    else:
                        prediction_color = 'red'

                    ax.plot([next_day_date, next_day_date],
                            [predicted_open, predicted_close],
                            color=prediction_color, linewidth=5)

                    # Add vertical label for the prediction
                    label_x = next_day_date + 0.15  # Shift label slightly to the right of the predicted prices
                    label_y = (predicted_open + predicted_close) / 2  # Y-coordinate for the label (average of open and close)
                    ax.text(label_x, label_y, 'Prediction', color='black', fontsize=8, rotation=270, ha='left', va='center')

                    # Hide the x-axis
                    ax.xaxis.set_visible(False)
                    self.__cache[symbol] = {'figure': fig, 'timestamp': time.time()}
                elif response.status == 429:
                    print('API request limit reached')
                else:
                    print(f'Error requesting data: {response.status}')
        except aiohttp.ClientError as e:
            print(f"Aiohttp client error: {e}")
        except asyncio.TimeoutError as e:
            print(f"Timeout error: {e}")
        except ValueError as e:
            print(f"data error, {e}")

    def get_graph(self, symbol):
        """Returns the graph for requested symbol"""
        print("cache")
        print("cache",self.__cache)
        return self.__cache.get(symbol, {}).get('figure', plt.figure())