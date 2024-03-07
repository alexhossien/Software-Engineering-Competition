
from tkinter import messagebox
import customtkinter as ctk
import asyncio

class mainScreenController: #defining all view events
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.frame = self.view.frameList["mainScreen"]  #This is the view that we are looking at
        self.compTickers =self.model.companyData.loadCompTick()
        self.compFollowedTkrs = self.model.userFollowing.getUserFollowing(self.model.loginAuth.currentUser)
        self.compFollowedNames = None
        self.recCompanies = None

        if self.compFollowedTkrs is None:
            self.compFollowedNames = self.model.companyData.convTickersToName(self.compFollowedTkrs)
            # self.frame.placeWidgets(self.companiesFollowedNames)

        self.frame.searchVar.trace_add("write", lambda name, index, mode, sv=self.frame.searchVar: self.search(sv.get()))
        self.bindEvents()
        # self.bindCompanyEvents()
    
    def bindCompanyEvents(self):
        """Binds the followOrUnfollow function to the buttons of the companies followed and recommended companies."""
        widgets = self.frame.companyWidgets
        for company, widget in widgets.items():
            print('company', company)
            widget["Btn"].configure(command=lambda company=company: self.followOrUnfollow(company))
            widget["viewMoreBtn"].configure(command=lambda  company=company: self.viewMoreClicked(company))

    def bindEvents(self): 
        """Binds the logout function to the logout button and the search function to the search bar."""
        self.frame.logoutBtn.configure(command=self.logout)
        self.frame.searchEntry.configure(textvariable=self.frame.searchVar)

    def viewMoreClicked(self, ticker):
        self.view.switchFrame("stockInfo")
        stockController = self.view.getStockInfoController()
        asyncio.create_task(self.asycn_viewMoreClicked(stockController, ticker))
        # await stockController.set_symbol(ticker)
        # await stockController.disp_stock_info()
    
    async def asycn_viewMoreClicked(self, stockController, ticker):
        await stockController.set_symbol(ticker)
        await stockController.disp_stock_info()
   
    def logout(self):
        """Logs out the user and returns to the login screen."""
        confirm = messagebox.askokcancel("Logout", "Are you sure you want to logout?")
        if confirm:
            self.model.loginAuth.logout()

    def followOrUnfollow(self, ticker):
        """Follows or unfollows a company based on the button clicked."""
        #ticker = self.compTickers[compName]
        if ticker in self.compFollowedTkrs:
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
        for widget in self.frame.companyWidgets.values():
            widget['label'].grid_forget()
            widget['Btn'].grid_forget()
        self.compFollowedTkrs = self.model.userFollowing.getUserFollowing(self.model.loginAuth.currentUser)
        if self.compFollowedTkrs is not None:
            self.companiesFollowedNames = self.model.companyData.convTickersToName(self.compFollowedTkrs)
        asyncio.run(self.frame.placeWidgets(self.compFollowedTkrs))
        self.recCompanies = self.model.companyData.getRecCompanies(self.compFollowedTkrs)
        print(self.recCompanies), "rec companies"
        asyncio.run(self.frame.placeRecWidgets(self.recCompanies))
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
                self.frame.dispSearchResults(self.model.companyData.convTickersToName([result['ticker'] for result in results]))
            elif keyword!= "":
                self.frame.dispSearchResults([])
            self.bindCompanyEvents()