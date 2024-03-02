
from tkinter import messagebox
import customtkinter as ctk


class mainScreenController: #defining all view events
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.frame = self.view.frameList["mainScreen"]  #This is the view that we are looking at
        self.compTickers =self.model.companyData.loadCompTick()
        self.compFollowedTkrs = self.model.userFollowing.getUserFollowing(self.model.loginAuth.currentUser)
        self.compFollowedNames = None

        if self.compFollowedTkrs is None:
            self.compFollowedNames = self.model.companyData.convTickersToName(self.compFollowedTkrs)
            # self.frame.placeWidgets(self.companiesFollowedNames)

        self.frame.searchVar.trace_add("write", lambda name, index, mode, sv=self.frame.searchVar: self.search(sv.get()))
        self.bindEvents()
        # self.bindCompanyEvents()
    
    def bindCompanyEvents(self):
        widgets = self.frame.companyWidgets
        for company, widget in widgets.items():
            widget["followBtn"].configure(command=lambda company=company: self.follow(company))
            widget["unfollowBtn"].configure(command=lambda company=company: self.unfollow(company))

    def bindEvents(self): #This binds the functions to buttons on the login form
        self.frame.logoutBtn.configure(command=self.logout)
        self.frame.searchEntry.configure(textvariable=self.frame.searchVar)

    def follow(self, compName):
        ticker = self.compTickers[compName]
        followed = self.model.userFollowing.followCompany(ticker)
        if followed:
            messagebox.showinfo("Success", f"You are now following {compName}")
            self.updateCompanies()
        else:
            messagebox.showerror("Error", f"You are already following {compName}")
    
    def logout(self):
        confirm = messagebox.askokcancel("Logout", "Are you sure you want to logout?")
        if confirm:
            self.model.loginAuth.logout()

    def unfollow(self, compName):
        ticker = self.compTickers[compName]
        confirm = messagebox.askokcancel("Unfollow", f"Are you sure you want to unfollow {compName}?" )
        if confirm:
            self.model.userFollowing.unfollowCompany(ticker)
            self.updateCompanies()
        
    def updateCompanies(self):
        for widget in self.frame.companyWidgets.values():
            widget['label'].grid_forget()
            widget['followBtn'].grid_forget()
            widget['unfollowBtn'].grid_forget()
        self.companiesFollowedTkrs = self.model.userFollowing.getUserFollowing(self.model.loginAuth.currentUser)
        if self.companiesFollowedTkrs is not None:
            self.companiesFollowedNames = self.model.companyData.convTickersToName(self.companiesFollowedTkrs)
        self.frame.placeWidgets(self.companiesFollowedNames)
        self.bindCompanyEvents()
    
    def search(self, keyword):
        results = self.model.companyData.searchCompany(keyword)
        if results:
            self.frame.dispSearchResults(self.model.companyData.convTickersToName([result['ticker'] for result in results]))
        else:
            self.frame.dispSearchResults([])
        self.bindCompanyEvents()