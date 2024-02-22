class loginController: #defining all view events
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.frame = self.view.frameList["Login"]  #This is the view that we are looking at
        self.bindEvents()

    def bindEvents(self): #This binds the functions to buttons on the login form
        self.frame.loginBtn.configure(command=self.signIn) #The button to have a function assigned
    
    def signIn(self): #The function itself
        username = self.frame.loginUser.get()
        password = self.frame.loginPass.get()
        data = {"username": username, "password": password} #prepares the data to pass to the model

        if self.model.loginAuth.login(data):
            self.view.switchFrame("mainScreen")