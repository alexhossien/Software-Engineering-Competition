"""Main model"""
from Models.loginAuth import loginAuth
from Models.regAuth import regAuth
from Models.current_info_model import CurrentInfo
from Models.stock_graph_model import StockGraph
from Models.current_news_model import CurrentNews
class Model: #Init all models here
    """Main model class"""
    def __init__(self):
        self.loginAuth = loginAuth()
        self.regAuth = regAuth()
        self.current_info_model = CurrentInfo()
        self.stock_graph_model = StockGraph()
        self.current_news_model = CurrentNews()