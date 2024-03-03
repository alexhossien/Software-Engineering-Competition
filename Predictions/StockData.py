import pandas as pd
import requests

class StockData:
    """Class for obtaining historical stock data."""

    def __init__(self, api_key):
        self.api_key = api_key

    def get_historical_data(self, symbol, output_size = 'compact'):
        """Get historical stock data for the specified symbol."""
        try:
            url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&outputsize={output_size}&apikey={self.api_key}'
            response = requests.get(url)
            data = response.json()
            return pd.DataFrame(data['Time Series (Daily)']).T
        except Exception as e:
            print(f"An error occurred: {e}")
            return None

    def preprocess_data(self, data):
        """Preprocess the historical stock data."""
        data = data[['4. close']]
        data.columns = ['Close']
        data.index = pd.to_datetime(data.index)
        return data.astype(float)