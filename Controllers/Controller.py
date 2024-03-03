"""Main controller"""
from Controllers.loginController import loginController
from Controllers.regController import regController
<<<<<<< HEAD
from Controllers.stock_info_controller import StockController
=======
from Controllers.mainScreenController import mainScreenController
>>>>>>> Fatima

class Controller:   #This is the lead controller, it initialises the others
    """Class for main controller"""
    def __init__(self, view, model):
        self.view = view
        self.model = model
<<<<<<< HEAD
        self.login_controller=loginController(view, model)
        self.reg_controller=regController(view, model)
        self.stock_info_controller=StockController(view, model)
=======
        self.loginController=loginController(view, model)
        self.regController=regController(view, model)
        self.mainScreenController=mainScreenController(view, model)
>>>>>>> Fatima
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
        else:
            self.view.switchFrame("Login")
        self.view.startMainLoop()
    