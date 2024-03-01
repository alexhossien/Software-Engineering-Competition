from Controllers.loginController import loginController
from Controllers.regController import regController
from Controllers.mainScreenController import mainScreenController

class Controller:   #This is the lead controller, it initialises the others
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.loginController=loginController(view, model)
        self.regController=regController(view, model)
        self.mainScreenController=mainScreenController(view, model)
        self.model.loginAuth.add_event_listener( #Add an event listener for the login system
            "loginAuth", self.auth_state    
        )

    def auth_state(self, data): #Checks if logged in or not
        print(self.model.loginAuth.loggedIn)
        if data.loggedIn:
            self.mainScreenController.updateCompanies()
            self.view.switchFrame("mainScreen")
        else:
            self.view.switchFrame("Login")
            
    def start(self):
        print(self.model.loginAuth.loggedIn)
        if self.model.loginAuth.loggedIn:
            self.view.switchFrame("mainScreen")
            self.mainScreenController.updateCompanies()
        else:
            self.view.switchFrame("Login")
            # self.mainScreenController.updateCompanies()
        self.view.startMainLoop()
    
    # def getCompFollowed(self):
    #     if self.model.loginAuth.loggedIn:
    #        print('yes')