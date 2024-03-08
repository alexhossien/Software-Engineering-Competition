import pandas as pd
import requests
from sklearn.linear_model import LinearRegression

class StockData:
    """Class for obtaining historical stock data and making predictions."""

    def __init__(self, api_key):
        self.api_key = api_key

    def get_historical_data(self, symbol, output_size='compact'):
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
        data = data[['1. open', '2. high', '3. low', '4. close']]  # Include both opening and closing prices
        data.columns = ['Open', 'High', 'Low', 'Close']
        data.index = pd.to_datetime(data.index)
        return data.astype(float)
    
    def train_model(self, X, y):
        """Train the linear regression model."""
        model = LinearRegression()
        model.fit(X, y)
        return model

    def predict_next_day_price(self, model, X):
        """Make predictions for the next day."""
        return model.predict(X[-1].reshape(1, -1))[0]

    def predict(self, symbol):
        """Predict the next day's stock prices."""
        historical_data = self.get_historical_data(symbol)
        if historical_data is None:
            return None
        data = self.preprocess_data(historical_data)
        X = data[['Close']].values
        y_high = data['High'].shift(-1).fillna(method='ffill').values
        y_low = data['Low'].shift(-1).fillna(method='ffill').values
        y_close = data['Close'].shift(-1).fillna(method='ffill').values
        y_open = data['Open'].shift(-1).fillna(method='ffill').values

        model_close = self.train_model(X, y_close)
        model_open = self.train_model(X, y_open)
        model_high = self.train_model(X, y_high)
        model_low = self.train_model(X, y_low)
        return {
            'predicted_close': self.predict_next_day_price(model_close, X),
            'predicted_open': self.predict_next_day_price(model_open, X),
            'predicted_high': self.predict_next_day_price(model_high, X),
            'predicted_low': self.predict_next_day_price(model_low, X)
        }