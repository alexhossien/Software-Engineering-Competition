from Models.viewedModel import viewedModel
import json
import os
import hashlib

class loginAuth(viewedModel):  #Model for login authentication
    def __init__(self):
        super().__init__()
        filename='users.json'
        self.loggedIn = False
        self.current_user = None
        self.filename = filename
        self.users = self.loadUsers()
    
    def loadUsers(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return json.load(f)
        else:
            return []
    
    def login(self, data): #No authentication is done yet, just placeholder
        email = data["email"]
        password = data["password"]
        self.loggedIn = True
        self.current_user = email
        self.trigger("loginAuth")
        return True
    
    
    def saveUsers(self):
        with open(self.filename, 'w') as f:
            json.dump(self.users, f, indent=4)
    
    
    def createAcc(self, data):
        if not all(data.values()):
            print("All fields are required")
            return False, "All fields are required"
        
        if data["password"] != data["confirm"]:
            print("Passwords do not match")
            return False, "Passwords do not match"
        for user in self.users:
            if user.get("email") == data["email"]:
                return False, "Email already exists"
        
        self.users.append({
            "email": data["email"], #Changed "username" to "email" to match the form
            "firstname": data["firstname"],
            "lastname": data["lastname"],
            "password": self.hash_passwrd(data["password"])
        })
        self.saveUsers()
        self.loggedIn = True
        self.current_user = data["firstname"]
        return True,None
        
    
    def hash_passwrd(self, password):
        hashPasswrd = hashlib.sha256(password.encode()).hexdigest()
        return hashPasswrd
    

