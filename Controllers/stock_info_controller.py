"""Controller for stock info page"""
import aiohttp
from Models.current_info_model import CurrentInfo as info
from Models.current_news_model import CurrentNews as news
from Models.stock_graph_model import StockGraph as graph
class StockController:
    """Class for stock info page controller"""
    def __init__(self, view, model):
        """Initialise the class"""
        self.view = view
        self.model = model
<<<<<<< Updated upstream
        self.frame = self.view.frameList['stockScreen']
        self.session = aiohttp.ClientSession()
        #self.prediction = model.predicted_graph
        self.stock_data = model.stock_data

    async def update_stock_data(self, symbol, predicted_price):
        """Update current information"""
        predicted_price = self.stock_data.predict(symbol)
        await self.model.info_model.update(self.session, symbol)
        await self.model.graph_model.update(symbol, predicted_price)
        await self.model.news_model.update(symbol)

    def get_stock_info(self, symbol):
        """Get stock information from cache"""
        return {
            'price': self.model.info_model.get_price(symbol),
            'change': self.model.info_model.get_change(symbol),
            'percent_change': self.model.info_model.get_change_percent(symbol),
            'open_price': self.model.info_model.get_open(symbol),
            'close_price': self.model.info_model.get_previous_close(symbol),
            'high_price': self.model.info_model.get_high(symbol),
            'low_price': self.model.info_model.get_low(symbol),
            'volume': self.model.info_model.get_volume(symbol)
=======
        self.symbol = None
        self.frame = self.view.frameList['stockInfo']
        #self.prediction = model.predicted_graph
        self.stock_data = model.stock_data
        self.info_model = info()
        self.news_model = news()
        self.graph_model = graph()
    async def update_stock_data(self, predicted_price):
        """Update current information"""
        session = aiohttp.ClientSession()

        await self.info_model.update(session, self.symbol)
        await self.graph_model.update(session, self.symbol, predicted_price)
        await self.news_model.update(session, self.symbol)

        await session.close()
    async def disp_stock_info(self):
        predicted_price = self.stock_data.predict(self.symbol)
        await self.update_stock_data(predicted_price)
        stock_info = self.get_stock_info()
        news_info = self.get_news_info()
        self.frame.disp_widgets(stock_info, news_info)
        #self.view.switchFrame('stockInfo')
    def get_stock_info(self):
        """Get stock information from cache"""
        return {
            'price': self.info_model.get_price(self.symbol),
            'change': self.info_model.get_change(self.symbol),
            'percent_change': self.info_model.get_change_percent(self.symbol),
            'open_price': self.info_model.get_open(self.symbol),
            'close_price': self.info_model.get_previous_close(self.symbol),
            'high_price': self.info_model.get_high(self.symbol),
            'low_price': self.info_model.get_low(self.symbol),
            'volume': self.info_model.get_volume(self.symbol)
>>>>>>> Stashed changes
        }

    def get_graph(self, symbol, predicted_price):
        """Get graph from cache"""
<<<<<<< Updated upstream
        return self.model.graph_model.get_graph(symbol, predicted_price)
=======
        return self.graph_model.get_graph(predicted_price)
>>>>>>> Stashed changes

    def get_news_info(self, symbol):
        """Get news info from cache"""
        return {
<<<<<<< Updated upstream
            'titles': self.model.news_model.get_titles(symbol),
            'summaries': self.model.news_model.get_summaries(symbol),
            'urls': self.model.news_model.get_urls(symbol),
            'sources': self.model.news_model.get_sources(symbol),
            'times published': self.model.news_model.get_times_published(symbol)
        }
=======
            'titles': self.news_model.get_titles(self.symbol),
            'summaries': self.news_model.get_summaries(self.symbol),
            'urls': self.news_model.get_urls(self.symbol),
            'sources': self.news_model.get_sources(self.symbol),
            'times_published': self.news_model.get_times_published(self.symbol)
        }
    def set_symbol(self, symbol):
        """Set the symbol"""
        self.symbol = symbol
        self.frame.symbol = symbol
        # self.disp_stock_info()
>>>>>>> Stashed changes
