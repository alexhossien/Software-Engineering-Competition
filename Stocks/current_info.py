import requests

class current_info:
    """Class for obtaining current stock information."""

    # TODO Change key to real key in production code
    __api_key = 'demo'
    __data = {}

    def update(self, symbol):
        """Update the current stock information for the specified ticker symbol."""
        try:
            url = f'https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey={self.__api_key}'
            r = requests.get(url).json()
            newData = self.__data
            newData[symbol] = r['Global Quote']
            self.__data = newData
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

    def getCurrentOpen(self, symbol) -> float:
        """Get the current opening price for the specified ticker symbol."""
        return float(self.__data[symbol]['02. open'])
    
    def getCurrentHigh(self, symbol) -> float:
        """Get the current high price for the specified ticker symbol."""
        return float(self.__data[symbol]['03. high'])
    
    def getCurrentLow(self, symbol) -> float:
        """Get the current low price for the specified ticker symbol."""
        return float(self.__data[symbol]['04. low'])

    def getCurrentPrice(self, symbol) -> float:
        """Get the current price for the specified ticker symbol."""
        return float(self.__data[symbol]['05. price'])
    
    def getCurrentVolume(self, symbol) -> int:
        """Get the current trading volume for the specified ticker symbol."""
        return int(self.__data()[symbol]['06. volume'])
    
    def getCurrentLatestTradingDay(self, symbol) -> str:
        """Get the current latest trading day for the specified ticker symbol."""
        return self.__data()[symbol]['07. latest trading day']
    
    def getCurrentPreviousClose(self, symbol) -> float:
        """Get the current previous closing price for the specified ticker symbol."""
        return float(self.__data()[symbol]['08. previous close'])
    
    def getCurrentChange(self, symbol) -> float:
        """Get the current nominal change from previous close for the specified ticker symbol."""
        return float(self.__data()[symbol]['09. change'])
    
    def getCurrentChangePercent(self, symbol) -> float:
        """Get the current percentage change from previous close for the specified ticker symbol."""
        return float(self.__data()[symbol]['10. change percent'])