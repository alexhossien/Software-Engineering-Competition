from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import numpy as np
import os

from StockData import StockData
from PredictedGraph import PredictedGraph

# Instantiate the StockData class with your Alpha Vantage API key loaded from environment.
stock_data = StockData(api_key=os.getenv("ALPHAVANTAGE_API_KEY", "demo"))

# Get historical stock data for a specific symbol (e.g., 'AAPL')
symbol = 'AAPL'
historical_data = stock_data.get_historical_data(symbol)

# Preprocess the data
data = stock_data.preprocess_data(historical_data)

# Create features (X) and target variable (y)
X = data[['Close']].values
y = data['Close'].shift(-1).ffill().values

# Train the linear regression model
model = LinearRegression()
model.fit(X, y)

# Make predictions for the next day
predicted_price = model.predict(X[-1].reshape(1, -1))[0]

# Import necessary modules
graph_instance = PredictedGraph()

# Update the graph with the predicted price
fig = graph_instance.update(np.append(y, predicted_price))

# Show the plot
plt.show()