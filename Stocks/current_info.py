import requests

class current_info:

    #TODO: Change key to real key in production code
    __api_key = 'demo'
    __data = {}
    
    def update(self, symbol):
        try:
            url = f'https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey={self.__api_key}'
            r = requests.get(url.replace(' ', symbol))
            newData = self.__data
            newData[symbol] = r.json()['Global Quote']
            self.__data = newData
        except requests.exceptions.RequestException:
            print('Error requesting data')

    def getCurrentOpen(self, symbol):
        return self.__data[symbol]['02. open']
    
    def getCurrentHigh(self, symbol):
        return self.__data[symbol]['03. high']
    
    def getCurrentLow(self, symbol):
        return self.__data[symbol]['04. low']

    def getCurrentPrice(self, symbol):
        return self.__data[symbol]['05. price']
    
    def getCurrentVolume(self, symbol):
        return self.__data()[symbol]['06. volume']
    
    def getCurrentLatestTradingDay(self, symbol):
        return self.__data()[symbol]['07. latest trading day']
    
    def getCurrentPreviousClose(self, symbol):
        return self.__data()[symbol]['08. previous close']
    
    def getCurrentChange(self, symbol):
        return self.__data()[symbol]['09. change']
    
    def getCurrentChangePercent(self, symbol):
        return self.__data()[symbol]['10. change percent']
