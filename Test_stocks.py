import unittest
import asyncio
import aiohttp
from Models.current_info_model import CurrentInfo as info
from Models.current_news_model import CurrentNews as news
from Models.userFollowing import UserFollowing as follows
from Models.companyData import CompanyData as company
from Predictions.StockData import StockData as Sdata
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from news.sentiment_analyser import sentiment_analyser as sentiment
class unitTests(unittest.TestCase):
    
    def setUp(self): #unittest auto runs this method when performing tests
        self.info_model = info()
        self.news_model = news()
        self.company_data = company()

        asyncio.run(self.setUp2())
        self.assertCount = 0
        self.userFollowing = follows()
    async def setUp2(self): #set up for the unit tests
        async with aiohttp.ClientSession() as session:
            ticker_symbol = 'TSLA'
            await self.info_model.update(session, ticker_symbol)
            await self.news_model.update(session, ticker_symbol)

        self.vars = {
            'price': self.info_model.get_price(ticker_symbol),
            'change': self.info_model.get_change(ticker_symbol),
            'percent_change': self.info_model.get_change_percent(ticker_symbol),
            'open_price': self.info_model.get_open(ticker_symbol),
            'close_price': self.info_model.get_previous_close(ticker_symbol),
            'high_price': self.info_model.get_high(ticker_symbol),
            'low_price': self.info_model.get_low(ticker_symbol),
            'volume': float(self.info_model.get_volume(ticker_symbol)),
            'prev_close': (self.info_model.get_previous_close(ticker_symbol))
        }

        self.newsVars = {
            'titles': self.news_model.get_titles(ticker_symbol),
            'summaries': self.news_model.get_summaries(ticker_symbol),
            'urls': self.news_model.get_urls(ticker_symbol),
            'sources': self.news_model.get_sources(ticker_symbol),
            'times published': self.news_model.get_times_published(ticker_symbol)
        }
        self.companyVars = {
            'companies': self.company_data.companies,
            'sectors': self.company_data.getSectors()
        }

    '''Testing Methods, anything methods beginning with "test" will be auto run by the tester'''
    
    def test_stock_vals(self): #Since we cant test the values against any flat numbers(since they constantly change), we can check certain facts to make sure that all the values are of the correct format
        self.assertTrue(self.vars.get('high_price')>=self.vars.get('low_price')) #low price can never be higher than high price
        self.assertCount += 1
        for i in self.vars:
            self.assertIsInstance(self.vars[i], float) #All values should be floats
            self.assertCount += 1

        expChange  = ((self.vars.get('price')/self.vars.get('close_price'))*100)-100

        self.assertAlmostEqual(self.vars.get('percent_change'), expChange, 1) #Checks to see if the percent change collected matches the expected value
        self.assertCount += 1
        ("\nSuccessful assertions: "+ str(self.assertCount))

    def test_news_vals(self): #Tests for news articles
        for i in self.newsVars:
            self.assertIsInstance(self.newsVars[i], list) #everything should be a list
            self.assertFalse(not(self.newsVars[i])) #No empty lists should be returned
            self.assertCount += 1
    def test_following(self): #Tests for stock following system  
        ticker_symbol = 'TSLA'
        companies = self.userFollowing.getUserFollowing('testemailFORUNITTESTS@mail.com') #Collects all current companies followed by the test user
        self.assertTrue(not(companies)) #The list should initially be empty
        self.userFollowing.followCompany(ticker_symbol)
        self.assertTrue(len(companies) == 1) #Now after following a company it should be a singleton list
        self.userFollowing.unfollowCompany(ticker_symbol)
        self.assertTrue(not(companies)) #After removing a company the list should be empty
    def test_company_data(self): #Tests for all company data related methods (retrieving, recommending and searching)
        self.assertFalse(not(self.companyVars.get('companies'))) 
        self.assertFalse(not(self.companyVars.get('sectors')))

        #This section follows three different companies for recommendation testing
        compFollowedTkrs = self.userFollowing.getUserFollowing('testemailFORUNITTESTS@mail.com') #Collects all current companies followed by the test user
        self.userFollowing.followCompany('TSLA')
        self.userFollowing.followCompany('GOOGL') #Generic stocks for recommendation
        self.userFollowing.followCompany('MCD')
        
        recoCompanies = self.company_data.getRecCompanies(compFollowedTkrs)
        print(recoCompanies) #For manual Testing
        self.assertFalse(not(recoCompanies))

        self.userFollowing.unfollowCompany('TSLA')
        self.userFollowing.unfollowCompany('GOOGL')
        self.userFollowing.unfollowCompany('MCD')

        searched = self.company_data.searchCompany('TSLA')
        self.assertEqual(searched[0].get('ticker'), 'TSLA')
    def test_predictions(self):
        stockData = Sdata('I1ZPGZT3TBFALW8H')
        self.symbol = 'TSLA'
        self.histData = stockData.get_historical_data(self.symbol)
        self.assertFalse(not(self.histData.to_dict())) #Convert the dataframe to a dict, to check that it is non-empty

        prep = stockData.preprocess_data(self.histData)
        X = prep[['Close']].values
        Y = prep['Close'].shift(-1).fillna(method = 'ffill').values
        #Should be prepped as a numpy array
        self.assertIsInstance(X, np.ndarray) 
        self.assertIsInstance(prep[['Open']].values, np.ndarray)


        model = stockData.train_model(X, Y)
        self.assertIsInstance(model, LinearRegression)

        # Make predictions for the next day
        predicted_price = stockData.predict_next_day_price(model, X)     
        self.assertIsInstance(predicted_price, float)  
        self.assertIsNotNone(predicted_price)
    def test_sentiment(self):
        article = self.newsVars['urls'][0]
        sentimentAnalyser = sentiment()
        sentimentAnalyser.download_nltk_resources()

        text = sentimentAnalyser.process_article(article)
        self.assertFalse(not(text))

        analysis = sentimentAnalyser.get_sentiment(article)
        self.assertIsInstance(analysis, float)

        phrase = sentimentAnalyser.phrase_generator(analysis)
        self.assertIsInstance(phrase, str)
        print(article)
        print (phrase)
        sentimentAnalyser.clear_cache()  #prepare for more tests

if __name__ == '__main__':
    unittest.main() 
    