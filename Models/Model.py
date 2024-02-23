from Models.loginAuth import loginAuth
from Models.regAuth import regAuth
class Model: #Init all models here
    def __init__(self):
        self.loginAuth = loginAuth()
        self.regAuth = regAuth()