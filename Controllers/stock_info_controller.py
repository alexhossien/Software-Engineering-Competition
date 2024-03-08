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
        self.symbol = None
        self.frame = self.view.frameList['stockInfo']
        #self.prediction = model.predicted_graph
        self.stock_data = model.stock_data
        
    async def update_stock_data(self, predicted_price):
        """Update current information"""
        async with aiohttp.ClientSession() as session:
            await self.model.current_info_model.update(session, self.symbol)
            await self.model.stock_graph_model.update(session, self.symbol, predicted_price)
            await self.model.current_news_model.update(session, self.symbol)
            
    async def disp_stock_info(self):
        predicted_price = self.stock_data.predict(self.symbol)
        await self.update_stock_data(predicted_price)
        stock_info = self.get_stock_info()
        news_info = self.get_news_info()
        graph = self.model.stock_graph_model.get_graph(self.symbol)
        sentiment_analyser = self.model.sentiment_analyser()
        self.view.switchFrame('stockInfo')
        self.frame.disp_widgets(stock_info, news_info, graph, sentiment_analyser)
        self.bind_events()

        #self.frame.placew()
    
    def get_stock_info(self):
        """Get stock information from cache"""
        return {
            'price': self.model.current_info_model.get_price(self.symbol),
            'change': self.model.current_info_model.get_change(self.symbol),
            'percent_change': self.model.current_info_model.get_change_percent(self.symbol),
            'open_price': self.model.current_info_model.get_open(self.symbol),
            'close_price': self.model.current_info_model.get_previous_close(self.symbol),
            'high_price': self.model.current_info_model.get_high(self.symbol),
            'low_price': self.model.current_info_model.get_low(self.symbol),
            'volume': self.model.current_info_model.get_volume(self.symbol)
        }

    def get_graph(self,  predicted_price):
        """Get graph from cache"""
        return self.model.stock_graph_model.get_graph(predicted_price)

    def get_news_info(self):
        """Get news info from cache"""
        return {
            'titles': self.model.current_news_model.get_titles(self.symbol),
            'summaries': self.model.current_news_model.get_summaries(self.symbol),
            'urls': self.model.current_news_model.get_urls(self.symbol),
            'sources': self.model.current_news_model.get_sources(self.symbol),
            'times_published': self.model.current_news_model.get_times_published(self.symbol)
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
