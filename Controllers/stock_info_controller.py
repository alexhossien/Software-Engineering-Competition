"""Controller for stock info page"""
import aiohttp

class StockController:
    """Class for stock info page controller"""
    def __init__(self, view, model):
        """Initialise the class"""
        self.view = view
        self.model = model
        self.symbol = None
        self.frame = self.view.frameList['stockInfo']
        self.session = aiohttp.ClientSession()
        #self.prediction = model.predicted_graph
        self.stock_data = model.stock_data

    async def update_stock_data(self, predicted_price):
        """Update current information"""
        
        await self.model.info_model.update(self.session, self.symbol)
        await self.model.graph_model.update(self.symbol, predicted_price)
        await self.model.news_model.update(self.symbol)
    
    async def disp_stock_info(self):
        predicted_price = await self.stock_data.predict()
        await self.update_stock_data(predicted_price)
        stock_info = self.get_stock_info()
        news_info = self.controller.get_news_info()
        self.frame.disp_widgets(stock_info, news_info)

    def get_stock_info(self):
        """Get stock information from cache"""
        return {
            'price': self.model.info_model.get_price(self.symbol),
            'change': self.model.info_model.get_change(self.ymbol),
            'percent_change': self.model.info_model.get_change_percent(self.symbol),
            'open_price': self.model.info_model.get_open(self.symbol),
            'close_price': self.model.info_model.get_previous_close(self.symbol),
            'high_price': self.model.info_model.get_high(self.symbol),
            'low_price': self.model.info_model.get_low(self.symbol),
            'volume': self.model.info_model.get_volume(self.symbol)
        }

    def get_graph(self,  predicted_price):
        """Get graph from cache"""
        return self.model.graph_model.get_graph(predicted_price)

    def get_news_info(self):
        """Get news info from cache"""
        return {
            'titles': self.model.news_model.get_titles(self.symbol),
            'summaries': self.model.news_model.get_summaries(self.symbol),
            'urls': self.model.news_model.get_urls(self.symbol),
            'sources': self.model.news_model.get_sources(self.symbol),
            'times published': self.model.news_model.get_times_published(self.symbol)
        }
    def set_symbol(self, symbol):
        """Set the symbol"""
        self.symbol = symbol
        # self.frame.symbol = symbol
        # self.disp_stock_info()