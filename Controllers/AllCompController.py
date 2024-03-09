import aiohttp
import asyncio
import webbrowser
import aiohttp
import webbrowser
import customtkinter as ctk
from tkinter import messagebox
from Controllers.stock_info_controller import StockController as controller

class AllCompController: #defining all view events
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.frame = self.view.frameList["allComp"]  #This is the view that we are looking at
        self.compTickers =self.model.companyData.loadCompTick()
    
    def bindEvents(self):
        self.frame.backBtn.configure(command=lambda: self.goBack())
    
    def goBack(self):
        self.view.switchFrame("mainScreen")
        # self.model.trigger("updateMainScreen")
    
    def DispCompanies(self):
        """Updates the companies followed and recommended companies on the main screen."""
        print("jhsdfbjw2")
        self.followedCompanies = self.model.userFollowing.getUserFollowing(self.model.loginAuth.currentUser)
        allCompanies = self.model.companyData.loadCompTick()
        asyncio.run(self.frame.disp_all_companies(allCompanies))
        self.bindEvents()
        self.bindCompanyEvents()
    
    def bindCompanyEvents(self):
        """Binds the followOrUnfollow function to the buttons of the companies followed and recommended companies."""
        widgets = self.frame.widgets
        for company, widget in widgets.items():
            print("company", company)
            # widget["Btn"].configure(command=lambda company=company: self.followOrUnfollow(company))
            widget["viewMoreBtn"].configure(command=lambda company=company: asyncio.run(self.viewMoreClicked(company)))

        
    async def viewMoreClicked(self, ticker):
        print(ticker)
        #stockController = self.controller.getStockInfoController()
        stockController = controller(self.view, self.model)
        stockController.set_symbol(ticker)
        await stockController.disp_stock_info()
    