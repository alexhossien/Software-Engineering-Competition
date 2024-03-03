"""Controller for stock info page"""
import aiohttp


class StockController:
    """Class for stock info page controller"""
    def __init__(self, view, model):
        """Initialise the class"""
        self.view = view
        self.info_model = model.current_info_model
        self.graph_model = model.stock_graph_model
        self.news_model = model.current_news_model
        self.session = aiohttp.ClientSession()

    async def update_stock_data(self, symbol):
        """Update current information"""
        await self.info_model.update(self.session, symbol)
        await self.graph_model.update(symbol)
        await self.news_model.update(symbol)

    def get_stock_info(self, symbol):
        """Get stock information from cache"""
        return {
            'price': self.info_model.get_price(symbol),
            'change': self.info_model.get_change(symbol),
            'percent_change': self.info_model.get_change_percent(symbol),
            'open_price': self.info_model.get_open(symbol),
            'close_price': self.info_model.get_previous_close(symbol),
            'high_price': self.info_model.get_high(symbol),
            'low_price': self.info_model.get_low(symbol),
            'volume': self.info_model.get_volume(symbol)
        }

    def get_graph(self, symbol):
        """Get graph from cache"""
        return self.graph_model.get_graph(symbol)

    def get_news_info(self, symbol):
        """Get news info from cache"""
        return {
            'titles': self.news_model.get_titles(symbol),
            'summaries': self.news_model.get_summaries(symbol),
            'urls': self.news_model.get_urls(symbol),
            'sources': self.news_model.get_sources(symbol),
            'times published': self.news_model.get_times_published(symbol)
        }
