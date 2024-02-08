import matplotlib.pyplot as plt
import numpy as np
import requests

class graph:
    """Class for creating graphs for stock prices."""

    # TODO Change key to real key in production code
    __api_key = 'demo'

    def update(self, symbol) -> plt.Figure:
        """Update graph for specified ticker symbol."""
        try:
            url = f'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=1min&apikey={self.__api_key}'
            r = requests.get(url).json()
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
        except requests.exceptions.HTTPError:
            print('HTTP error')
        except requests.exceptions.ConnectTimeout:
            print('Timeout occured while connecting')
        except requests.exceptions.ConnectionError:
            print('Connection error')
        except requests.exceptions.JSONDecodeError:
            print('Error decoding JSON')
        except requests.exceptions.RequestException:
            print('Error Occured')