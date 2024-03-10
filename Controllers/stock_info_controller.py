"""Controller for stock info page"""
import aiohttp
import asyncio
from tkinter import messagebox
class StockController:
    """Class for stock info page controller"""
    def __init__(self, view, model):
        """Initialise the class"""
        self.view = view
        self.model = model
        self.symbol = None
        self.frame = self.view.frameList['stockInfo']
        self.mainScreen = self.view.frameList['mainScreen']
        #self.prediction = model.predicted_graph
        self.stock_data = model.stock_data
        self.followedCompanies = self.model.userFollowing.getUserFollowing(self.model.loginAuth.currentUser)
    
    # def bindCompanyEvents(self):
    #     """Binds the followOrUnfollow function to the buttons of the companies followed and recommended companies."""
    #     followWidgets = self.frame.followWidgets
    #     recWidgets = self.frame.RecWidgets
    #     for company, widget in followWidgets.items():
    #         print("company", company)
    #         widget["Btn"].configure(command=lambda company=company: self.followOrUnfollow(company))
    #         widget["viewMoreBtn"].configure(command=lambda company=company: asyncio.run(self.viewMoreClicked(company)))
    #     for company, widget in recWidgets.items():
    #         widget["Btn"].configure(command=lambda company=company: self.followOrUnfollow(company))
    #         widget["viewMoreBtn"].configure(command=lambda company=company: asyncio.run(self.viewMoreClicked(company)))
    
    def is_followed(self):
        """Check if the company is followed"""
        self.followedCompanies = self.model.userFollowing.getUserFollowing(self.model.loginAuth.currentUser)
        if self.symbol in self.followedCompanies:
            return True
        return False
    
    def updateFollowing(self):
        """Update the list of companies followed."""
        if self.is_followed():
            self.frame.disp_followed("Unfollow")
        else:
            self.frame.disp_followed("Follow")
        self.bind_events()
    
    # def updateMainScreen(self):
    #     """Updates the companies followed and recommended companies on the main screen."""
    #     for widget in self.mainScreen.followWidgets.values():
    #         widget['label'].grid_forget()
    #         widget['Btn'].grid_forget()
    #     for widget in self.mainScreen.RecWidgets.values():
    #         widget['label'].grid_forget()
    #         widget['Btn'].grid_forget()
    #     self.ticks = self.model.userFollowing.getUserFollowing(self.model.loginAuth.currentUser)
    #     self.recCompanies = self.model.companyData.getRecCompanies(self.ticks)
    #     asyncio.run(self.mainScreen.placeRecWidgets(self.recCompanies))
    #     asyncio.run(self.mainScreen.placeWidgets(self.ticks))
    #     self.bindCompanyEvents()
    
    
    
    
    def followOrUnfollow(self):
        """Follows or unfollows a company based on the button clicked."""
        #ticker = self.compTickers[compName]
        if self.is_followed():
            confirm = messagebox.askokcancel("Unfollow", f"Are you sure you want to unfollow {self.symbol}?" )
            if confirm:
                self.model.userFollowing.unfollowCompany(self.symbol)
        else:
            #ticker = self.compTickers[compName]
            self.model.userFollowing.followCompany(self.symbol)
            messagebox.showinfo("Success", f"You are now following {self.symbol}")
        self.updateFollowing()
        
        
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
        sentiment_analyser = self.model.sentiment_analyser
        self.view.switchFrame('stockInfo')
        self.frame.disp_widgets(stock_info, news_info, graph, sentiment_analyser, predicted_price)
        self.updateFollowing()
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
        self.frame.followedorUnfollowBtn.configure(command= lambda: self.followOrUnfollow())
                                                                                                                                                    
    def go_back(self):
        self.view.switchFrame('mainScreen')
        self.model.userFollowing.triggerMainScreen("updateMainScreen")
    
    # async def viewMoreClicked(self, ticker):
    #     self.set_symbol(ticker)
    #     await self.disp_stock_info()
