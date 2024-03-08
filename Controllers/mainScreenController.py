
from tkinter import messagebox
from Controllers.stock_info_controller import StockController
from Controllers.async_utils import run_async
import customtkinter as ctk
import asyncio
from Controllers.stock_info_controller import StockController as controller
from Controllers.stock_info_controller import StockController as controller
class mainScreenController: #defining all view events
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.frame = self.view.frameList["mainScreen"]  #This is the view that we are looking at
        self.compTickers =self.model.companyData.loadCompTick()
        self.compFollowedNames = None
        self.recCompanies = None

            # self.frame.placeWidgets(self.companiesFollowedNames)

        self.frame.searchVar.trace_add("write", lambda name, index, mode, sv=self.frame.searchVar: self.search(sv.get()))
        self.bindEvents()
        # self.bindCompanyEvents()
    
    def bindCompanyEvents(self):
        """Binds the followOrUnfollow function to the buttons of the companies followed and recommended companies."""
        followWidgets = self.frame.followWidgets
        recWidgets = self.frame.RecWidgets
        for company, widget in followWidgets.items():
            widget["Btn"].configure(command=lambda company=company: self.followOrUnfollow(company))
            widget["viewMoreBtn"].configure(command=lambda company=company: asyncio.run(self.viewMoreClicked(company)))
        for company, widget in recWidgets.items():
            widget["Btn"].configure(command=lambda company=company: self.followOrUnfollow(company))
            widget["viewMoreBtn"].configure(command=lambda company=company: asyncio.run(self.viewMoreClicked(company)))
    
    def bindSearchEvents(self):
        """Binds the search function to the search bar."""
        for company,widget in self.frame.searchWidgets.items():
            widget["Btn"].configure(command=lambda company=company: asyncio.run(self.viewMoreClicked(company)))
            
        
    def bindEvents(self): 
        """Binds the logout function to the logout button and the search function to the search bar."""
        self.frame.logoutBtn.configure(command=self.logout)
        self.frame.searchEntry.configure(textvariable=self.frame.searchVar)

    async def viewMoreClicked(self, ticker):
        print(ticker)
        #stockController = self.controller.getStockInfoController()
        stockController = controller(self.view, self.model)
        stockController.set_symbol(ticker)
        await stockController.disp_stock_info()
        #self.view.switchFrame("stockInfo")
    
   

    async def viewMoreClicked(self, ticker):
        print(ticker)
        #stockController = self.controller.getStockInfoController()
        stockController = controller(self.view, self.model)
        stockController.set_symbol(ticker)
        await stockController.disp_stock_info()
        #self.view.switchFrame("stockInfo")
    
   
    def logout(self):
        """Logs out the user and returns to the login screen."""
        confirm = messagebox.askokcancel("Logout", "Are you sure you want to logout?")
        if confirm:
            self.model.loginAuth.logout()

    def followOrUnfollow(self, ticker):
        """Follows or unfollows a company based on the button clicked."""
        #ticker = self.compTickers[compName]
        self.ticks = self.model.userFollowing.getUserFollowing(self.model.loginAuth.currentUser)
        if ticker in self.ticks:
            confirm = messagebox.askokcancel("Unfollow", f"Are you sure you want to unfollow {ticker}?" )
            if confirm:
                self.model.userFollowing.unfollowCompany(ticker)
        else:
            #ticker = self.compTickers[compName]
            self.model.userFollowing.followCompany(ticker)
            messagebox.showinfo("Success", f"You are now following {ticker}")
        self.updateCompanies()

    def updateCompanies(self):
        """Updates the companies followed and recommended companies on the main screen."""
        for widget in self.frame.followWidgets.values():
            widget['label'].grid_forget()
            widget['Btn'].grid_forget()
        for widget in self.frame.RecWidgets.values():
            widget['label'].grid_forget()
            widget['Btn'].grid_forget()
        self.ticks = self.model.userFollowing.getUserFollowing(self.model.loginAuth.currentUser)
        print(self.ticks)
        self.recCompanies = self.model.companyData.getRecCompanies(self.ticks)

        asyncio.run(self.frame.placeRecWidgets(self.recCompanies))

        asyncio.run(self.frame.placeWidgets(self.ticks))

        self.bindCompanyEvents()

    def search(self, keyword):
        """Searches for companies based on the keyword entered in the search bar.
        if the keyword is empty, the search results frame is hidden."""
        if keyword.strip() == "":
            if hasattr(self.frame, 'searchResFrame'):
                self.frame.searchResFrame.grid_forget()
        else:
            results = self.model.companyData.searchCompany(keyword)
            if results:
                res_dict = {}
                for res in results:
                    ticker = res['ticker']
                    name = self.model.companyData.convTickersToName([ticker])
                    res_dict[ticker] = name
                self.frame.dispSearchResults(res_dict)
            elif keyword!= "":
                self.frame.dispSearchResults([])
            self.bindCompanyEvents()
            self.bindSearchEvents()