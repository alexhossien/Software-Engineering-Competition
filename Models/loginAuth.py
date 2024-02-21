from Models.viewedModel import viewedModel
class loginAuth(viewedModel):  #Model for login authentication
    def __init__(self):
        super().__init__()
        self.loggedIn = False
        self.current_user = None
    
    def login(self, data): #No authentication is done yet, just placeholder
        username = data["username"]
        password = data["password"]
        self.loggedIn = True
        self.current_user = username
        self.trigger("loginAuth")
        return True
    
