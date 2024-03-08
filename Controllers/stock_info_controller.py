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
        self.symbol = None
        self.frame = self.view.frameList['stockInfo']
        self.symbol = None
        self.frame = self.view.frameList['stockInfo']
        #self.prediction = model.predicted_graph
        self.stock_data = model.stock_data
        self.info_model = info()
        self.news_model = news()
        self.graph_model = graph()
        

    async def update_stock_data(self, predicted_price):
        """Update current information"""
        async with aiohttp.ClientSession() as session:
            await self.info_model.update(session, self.symbol)
            await self.graph_model.update(session, self.symbol, predicted_price)
            await self.news_model.update(session, self.symbol)
            
    async def disp_stock_info(self):
        predicted_price = self.stock_data.predict(self.symbol)
        await self.update_stock_data(predicted_price)
        stock_info = self.get_stock_info()
        news_info = self.get_news_info()
        graph = self.model.stock_graph_model.get_graph(self.symbol)
        self.view.switchFrame('stockInfo')
        self.frame.disp_widgets(stock_info, news_info, graph)
        self.bind_events()

        #self.frame.placew()
    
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
        }

    def get_graph(self,  predicted_price):
        """Get graph from cache"""
        return self.graph_model.get_graph(predicted_price)

    def get_news_info(self):
        """Get news info from cache"""
        return {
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

    def bind_events(self):
        self.frame.back_button.configure(command=self.go_back)

    def go_back(self):
        self.view.switchFrame('mainScreen')