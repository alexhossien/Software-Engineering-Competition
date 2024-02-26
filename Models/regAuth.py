from Models.viewedModel import viewedModel
import json
import os
import hashlib
import re

class regAuth(viewedModel):  #Model for login authentication
    def __init__(self):
        super().__init__()
        filename='users.json'
        self.loggedIn = False
        self.current_user = None
        self.filename = filename
        self.users = self.loadUsers()
        self.salt = None
    
    def loadUsers(self): #Load users from file
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return json.load(f)
        else:
            return []
    
    def saveUsers(self): #Save users to file
        with open(self.filename, 'w') as f:
            json.dump(self.users, f, indent=4)
    
    def passwordValid(self, password):#Check if password is valid
        passwordRegex = re.compile(r'^(?=.*[a-z])(?=.*[A-Z]).{8,}$')
        return passwordRegex.match(password) is not None
    
    def emailValid(self, email): #Check if email is valid
        emailRegex = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
        return emailRegex.match(email) is not None
    
    def emailExists(self, email): #Check if email exists
        return any(user.get("email") == email for user in self.users)
    
    def createAcc(self, data): #Create account
        self.salt = os.urandom(16).hex()
        if not all(data.values()):
            return False, "All fields are required"
        
        if not self.emailValid(data["email"]):
            return False, "Invalid email"
        
        if not self.passwordValid(data["password"]):
            print(self.passwordValid(data["password"]))
            return False, "Password must contain at least 8 characters, an uppercase letter, a lowercase letter, a number, and a special character"
        
        if data["password"] != data["confirm"]:
            print("Passwords do not match")
            return False, "Passwords do not match"
        
        if self.emailExists(data["email"]):
            print(self.emailExists(data["email"]))
            return False, "Email already exists"
        

        self.users.append({
            "email": data["email"], #Changed "username" to "email" to match the form
            "firstname": data["firstname"],
            "lastname": data["lastname"],
            "password": self.hash_passwrd(data["password"]),
            "salt": self.salt
        })
        self.saveUsers()
        self.loggedIn = True
        self.current_user = data["firstname"]
        return True,None
        
    
    def hash_passwrd(self, password): #Hash password
        saltedPasswrd = password + self.salt
        hashPasswrd = hashlib.sha256(saltedPasswrd.encode()).hexdigest()
        return hashPasswrd