import requests

class current_info:
    """Class for obtaining current stock information."""

    # TODO: Change key to real key in production code
    __api_key = 'I1ZPGZT3TBFALW8H'
    __data = {}

    def update(self, symbol):
        """Update the current stock information for the specified ticker symbol."""
        try:
            url = f'https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey={self.__api_key}'
            r = requests.get(url.replace(' ', symbol))
            newData = self.__data
            newData[symbol] = r.json()['Global Quote']
            self.__data = newData
        except requests.exceptions.RequestException:
            print('Error requesting data')

    def getCurrentOpen(self, symbol):
        """Get the current opening price for the specified ticker symbol."""
        return self.__data[symbol]['02. open']
    
    def getCurrentHigh(self, symbol):
        """Get the current high price for the specified ticker symbol."""
        return self.__data[symbol]['03. high']
    
    def getCurrentLow(self, symbol):
        """Get the current low price for the specified ticker symbol."""
        return self.__data[symbol]['04. low']

    def getCurrentPrice(self, symbol):
        """Get the current price for the specified ticker symbol."""
        return self.__data[symbol]['05. price']
    
    def getCurrentVolume(self, symbol):
        """Get the current trading volume for the specified ticker symbol."""
        return self.__data()[symbol]['06. volume']
    
    def getCurrentLatestTradingDay(self, symbol):
        """Get the current latest trading day for the specified ticker symbol."""
        return self.__data()[symbol]['07. latest trading day']
    
    def getCurrentPreviousClose(self, symbol):
        """Get the current previous closing price for the specified ticker symbol."""
        return self.__data()[symbol]['08. previous close']
    
    def getCurrentChange(self, symbol):
        """Get the current nominal change from previous close for the specified ticker symbol."""
        return self.__data()[symbol]['09. change']
    
    def getCurrentChangePercent(self, symbol):
        """Get the current percentage change from previous close for the specified ticker symbol."""
        return self.__data()[symbol]['10. change percent']