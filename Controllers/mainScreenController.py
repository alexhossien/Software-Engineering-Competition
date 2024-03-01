
import tkinter
from tkinter import Frame, Label, Entry, Checkbutton, Button, BooleanVar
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
            self.frame.placeWidgets(self.companiesFollowedNames)
        self.bindEvents()
        self.bindCompanyEvents()
    
    def bindCompanyEvents(self):
        widgets = self.frame.companyWidgets
        for company, widget in widgets.items():
            widget["followBtn"].configure(command=lambda company=company: self.follow(company))
            widget["unfollowBtn"].configure(command=lambda company=company: self.unfollow(company))

    def bindEvents(self): #This binds the functions to buttons on the login form
        pass

    def follow(self, compName):
        ticker = self.compTickers[compName]
        self.model.userFollowing.followCompany(ticker)
        self.updateCompanies()  
    
    # def setCompaniesFollowed(self, companies_followed):
    #     self.companies_followed = companies_followed
    #     self.frame.placeWidgets(self.companies_followed)
    #     self.bindCompanyEvents()


    def unfollow(self, compName):
        ticker = self.compTickers[compName]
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