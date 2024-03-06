"""Controller for stock info page"""
import aiohttp

class StockController:
    """Class for stock info page controller"""
    def __init__(self, view, model):
        """Initialise the class"""
        self.view = view
        self.model = model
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
        }

    def get_graph(self, symbol, predicted_price):
        """Get graph from cache"""
        return self.model.graph_model.get_graph(symbol, predicted_price)

    def get_news_info(self, symbol):
        """Get news info from cache"""
        return {
            'titles': self.model.news_model.get_titles(symbol),
            'summaries': self.model.news_model.get_summaries(symbol),
            'urls': self.model.news_model.get_urls(symbol),
            'sources': self.model.news_model.get_sources(symbol),
            'times published': self.model.news_model.get_times_published(symbol)
        }