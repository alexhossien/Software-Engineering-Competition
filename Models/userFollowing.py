import json
from Models.viewedModel import viewedModel
from Models import *


class UserFollowing:
    def __init__(self):
        super().__init__()
        self.email = None
        self.companiesFollowed = []
        if self.email is not None:
            self.getUserFollowing()
    
    def followCompany(self, ticker):
        if ticker not in self.companiesFollowed:
            self.companiesFollowed.append(ticker)
            self.addToJson()
            return True
        return False
        
    
    def unfollowCompany(self,ticker):
        if ticker in self.companiesFollowed:
            self.companiesFollowed.remove(ticker)
            self.addToJson()
    
    def getUserFollowing(self, email):
        try:
            with open('userCompanyFollowing.json', 'r') as file:
                self.email = email
                data = json.load(file)
                user_data = next((item for item in data if item["email"] == email), None)
                if user_data is not None:
                    self.companiesFollowed = user_data["companiesFollowing"]
        except FileNotFoundError:
            self.companiesFollowed = []
        except json.JSONDecodeError as e:
            self.companiesFollowed = []
        return self.companiesFollowed

    def addToJson(self):
        try:
            with open('userCompanyFollowing.json', 'r') as f:
                data = json.load(f)
        except FileNotFoundError:
            data = []
        for user_data in data:
            if user_data["email"] == self.email:
                user_data["companiesFollowing"] = self.companiesFollowed
                break
        else:
            data.append({
                "email": self.email,
                "companiesFollowed": self.companiesFollowed,
            })
        with open('userCompanyFollowing.json', 'w') as f:
            json.dump(data, f, indent=4)
    
    def setEmail(self, email):
        self.email = email
        self.getUserFollowing(email)