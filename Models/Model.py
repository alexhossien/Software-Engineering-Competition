from Models.loginAuth import loginAuth
# from Models.regAuth import regAuth
from Models.companyData import CompanyData
from Models.userFollowing import UserFollowing
class Model: #Init all models here
    def __init__(self):
        self.loginAuth = loginAuth()
        # self.regAuth = regAuth()
        self.companyData = CompanyData()
        self.userFollowing = UserFollowing()
        
    
    
    
