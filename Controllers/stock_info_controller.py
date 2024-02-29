"""Controller for stock info page"""
import aiohttp


class StockController:
    """Class for stock info page controller"""
    def __init__(self, view, ticker_symbol, models: dict):
        """Initialise the class"""
        self.view = view
        self.ticker_symbol = ticker_symbol
        self.info_model = models.get('info_model')
        self.graph_model = models.get('graph_model')
        self.news_model = models.get('news_model')
        self.session = aiohttp.ClientSession()

    async def update_stock_data(self):
        """Update current information"""
        await self.info_model.update(self.session, self.ticker_symbol)
        await self.graph_model.update(self.ticker_symbol)
        await self.news_model.update(self.ticker_symbol)

    def get_stock_info(self):
        """Get stock information from cache"""
        return {
            'price': self.info_model.get_price(self.ticker_symbol),
            'change': self.info_model.get_change(self.ticker_symbol),
            'percent_change': self.info_model.get_change_percent(self.ticker_symbol),
            'open_price': self.info_model.get_open(self.ticker_symbol),
            'close_price': self.info_model.get_previous_close(self.ticker_symbol),
            'high_price': self.info_model.get_high(self.ticker_symbol),
            'low_price': self.info_model.get_low(self.ticker_symbol),
            'volume': self.info_model.get_volume(self.ticker_symbol)
        }

    def get_graph(self):
        """Get graph from cache"""
        return self.graph_model.get_graph()

    def get_news_info(self):
        """Get news info from cache"""
        return {
            'titles': self.news_model.get_titles(self.ticker_symbol),
            'summaries': self.news_model.get_summaries(self.ticker_symbol),
            'urls': self.news_model.get_urls(self.ticker_symbol),
            'sources': self.news_model.get_sources(self.ticker_symbol),
            'times published': self.news_model.get_times_published(self.ticker_symbol)
        }
