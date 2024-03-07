"""Main controller"""
from Views import Login as login
from Views import MainScreen as mainScreen
from Views import Register as register
from Views import Following as following
from Views import stock_info_screen as stock_info
from Controllers.loginController import loginController
from Controllers.regController import regController
from Controllers.mainScreenController import mainScreenController
from Controllers.stock_info_controller import StockController

import asyncio
class Controller:   #This is the lead controller, it initialises the others
    """Class for main controller"""
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.loginController=loginController(view, model)
        self.regController=regController(view, model)
        self.mainScreenController=mainScreenController(view, model)
        self.StockController=StockController(view, model)
        # self.addFrame(login.loginFrame, "Login")
        # self.addFrame(mainScreen.mainScreenFrame, "mainScreen")
        # self.addFrame(register.RegisterFrame, "register")
        # self.addFrame(stock_info.StockFrame, "stockInfo")
        # self.view.addFrame(login.loginFrame, "Login", self.loginController)
        # self.view.addFrame(register.RegisterFrame, "register", self.regController)
        # self.view.addFrame(mainScreen.mainScreenFrame, "mainScreen", self.mainScreenController)
        #self.view.addFrame(stock_info.StockFrame, "stockInfo", self.StockController)
        self.model.loginAuth.add_event_listener( #Add an event listener for the login system
            "loginAuth", self.auth_state    
        )

    def auth_state(self, data): #Checks if logged in or not
        if data.loggedIn:
            self.mainScreenController.updateCompanies()
            self.view.switchFrame("mainScreen")
        else:
            self.view.switchFrame("Login")
            
    def start(self):
        if self.model.loginAuth.loggedIn:
            self.view.switchFrame("mainScreen")
            self.mainScreenController.updateCompanies()
            self
        else:
            self.view.switchFrame("Login")
        self.view.startMainLoop()
    def getStockInfoController(self):

        return self.StockController