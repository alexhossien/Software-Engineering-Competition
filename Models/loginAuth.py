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
    
    def loadUsers(self): #Load users from file
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return json.load(f)
        else:
            return []
    
    def login(self, data): #Login user and check if user exists
        email = data["email"]
        password = data["password"]
        if not email or not password:
            return False, "All fields are required"
        user = next((user for user in self.users if user["email"] == email), None)
        if user:
            salt = user.get("salt")
            hashedPasswrd = self.hash_passwrd(password, salt)
            if hashedPasswrd == user.get("password"):
                self.loggedIn = True
                self.current_user = email
                return True, None
            else:
                return False, "Invalid email or password. Please try again."

        else:
            return False, "Invalid email or password. Please try again."
    
    def hash_passwrd(self, password, salt): #Hash password
        saltedPasswrd = (password + salt).encode()
        hashPasswrd = hashlib.sha256(saltedPasswrd).hexdigest()
        return hashPasswrd
    
    
    

