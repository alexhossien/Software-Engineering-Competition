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
        # self.frame.registerBtn.configure(command = self.register)#The button to have a function assigned
    
    def signIn(self): #The function itself
        email = self.frame.loginEmail.get()
        password = self.frame.loginPass.get()
        data = {"email": email, "password": password} #prepares the data to pass to the model
        succesful, errorMessage = self.model.loginAuth.login(data)
        if succesful:
            self.view.switchFrame("mainScreen")
        else:
            messagebox.showerror("Error", errorMessage )
        
    
    def register(self):
        email = self.frame.registerEmail.get()
        fname = self.frame.registerUserFname.get()
        lname = self.frame.registerUserLname.get()
        password = self.frame.registerPass.get()
        confirm = self.frame.confirmPass.get()
        data = {"email": email, "firstname": fname, "lastname": lname, "password": password, "confirm": confirm}
        succesful,errorMessage = self.model.loginAuth.createAcc(data)
        if succesful:
            self.view.switchFrame("mainScreen")
        else:
            messagebox.showerror("Error", errorMessage)
