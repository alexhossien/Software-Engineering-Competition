from Models.currentInfoModel import CurrentInfo
from Models.stockGraphModel import StockGraph
import asyncio

class StockController:
    def __init__(self, view, ticker_symbol):
        self.view = view
        self.ticker_symbol = ticker_symbol
        self.info_model = CurrentInfo()
        self.graph_model = StockGraph()

    async def update_stock_data(self):
        await self.info_model.update(self.ticker_symbol)
        fig = await self.graph_model.update(self.ticker_symbol)
        return fig

    def get_stock_info(self):
        return {
            'price': self.info_model.getPrice(self.ticker_symbol),
            'change': self.info_model.getChange(self.ticker_symbol),
            'percent_change': self.info_model.getChangePercent(self.ticker_symbol),
            'open_price': self.info_model.getOpen(self.ticker_symbol),
            'close_price': self.info_model.getPreviousClose(self.ticker_symbol),
            'high_price': self.info_model.getHigh(self.ticker_symbol),
            'low_price': self.info_model.getLow(self.ticker_symbol),
            'volume': self.info_model.getVolume(self.ticker_symbol)
        }