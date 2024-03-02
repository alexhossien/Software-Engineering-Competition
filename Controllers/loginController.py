from tkinter import messagebox


class loginController: #defining all view events
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.frame = self.view.frameList["Login"]  #This is the view that we are looking at
        self.bindEvents()

    def bindEvents(self): #This binds the functions to buttons on the login form
        self.frame.loginBtn.configure(command=self.signIn) 
        self.frame.createAccBtn.configure(command=lambda: self.view.switchFrame("register"))
        
    
    def signIn(self): #get the data from the form and pass it to the model
        email = self.frame.loginEmail.get()
        password = self.frame.loginPass.get()
        data = {"email": email, "password": password} #prepares the data to pass to the model
        succesful,errorMessage = self.model.loginAuth.login(data)
        if succesful:
            self.view.switchFrame("mainScreen")
            self.model.userFollowing.setEmail(email)
        else:
            messagebox.showerror("Error", errorMessage )
        
