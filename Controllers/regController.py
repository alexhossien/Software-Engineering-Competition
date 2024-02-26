from tkinter import messagebox


class regController: #defining all view events
    def __init__(self, view, model):
        self.view = view
        self.model = model
        self.frame = self.view.frameList["register"]  #This is the view that we are looking at
        self.bindEvents()
    
    def bindEvents(self):
        self.frame.registerBtn.configure(command=self.register)
        print('swgg')
        self.frame.loginBtn.configure(command=lambda: self.view.switchFrame("Login"))
    

    def register(self): #get the data from the form and pass it to the model
        email = self.frame.registerEmail.get()
        fname = self.frame.registerUserFname.get()
        lname = self.frame.registerUserLname.get()
        password = self.frame.registerPass.get()
        confirm = self.frame.confirmPass.get()
        data = {"email": email, "firstname": fname, "lastname": lname, "password": password, "confirm": confirm}
        succesful,errorMessage = self.model.regAuth.createAcc(data)
        if succesful:
            self.view.switchFrame("mainScreen")
        else:
            messagebox.showerror("Error", errorMessage)
