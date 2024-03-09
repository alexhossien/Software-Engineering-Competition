"""Main model"""
from Models.loginAuth import loginAuth
# from Models.regAuth import regAuth
from Models.current_info_model import CurrentInfo
from Models.stock_graph_model import StockGraph
from Models.current_news_model import CurrentNews
from Models.companyData import CompanyData
from Models.userFollowing import UserFollowing
from Models.sentiment_analyser import SentimentAnalyser
from Models.notifications_model import NotificationManager
#from Predictions.PredictedGraph import PredictedGraph
from Predictions.StockData import StockData

class Model: #Init all models here
    """Main model class"""
    def __init__(self):
        self.loginAuth = loginAuth()
        # self.regAuth = regAuth()
        self.companyData = CompanyData()
        self.userFollowing = UserFollowing()
        self.current_info_model = CurrentInfo()
        self.stock_graph_model = StockGraph()
        self.current_news_model = CurrentNews()
        #self.predicted_graph = PredictedGraph()
        self.stock_data = StockData('I1ZPGZT3TBFALW8H')
        self.sentiment_analyser = SentimentAnalyser()
        self.sentiment_analyser.download_nltk_resources()
        self.notification_manager = NotificationManager()