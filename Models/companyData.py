import json
import random
from Models.viewedModel import viewedModel

class CompanyData(viewedModel):
    def __init__(self):
        super().__init__()
        self.companies = [
            {"ticker": "AAPL", "name": "Apple Inc.", "sector": "Information Technology"},
            {"ticker": "MSFT", "name": "Microsoft", "sector": "Information Technology"},
            {"ticker": "IBM", "name": "IBM", "sector": "Information Technology"},
            {"ticker": "ADSK", "name": "Autodesk", "sector": "Information Technology"},
            {"ticker": "CRM", "name": "Salesforce", "sector": "Information Technology"},
            {"ticker": "SSNLF", "name": "Samsung", "sector": "Information Technology"},
            {"ticker": "HPQ", "name": "HP Inc", "sector": "Information Technology"},
            {"ticker": "AMZN", "name": "Amazon", "sector": "Consumer Discretionary"},
            {"ticker": "ABNB", "name": "Airbnb", "sector": "Consumer Discretionary"},
            {"ticker": "EBAY", "name": "eBay", "sector": "Consumer Discretionary"},
            {"ticker": "UBER", "name": "Uber", "sector": "Consumer Discretionary"},
            {"ticker": "MCD", "name": "McDonald's", "sector": "Consumer Discretionary"},
            {"ticker": "NKE", "name": "Nike, Inc", "sector": "Consumer Discretionary"},
            {"ticker": "TSLA", "name": "Tesla, Inc.", "sector": "Consumer Discretionary"},
            {"ticker": "NFLX", "name": "Netflix", "sector": "Communication Services"},
            {"ticker": "DIS", "name": "Walt Disney", "sector": "Communication Services"},
            {"ticker": "WBD", "name": "Warner Bros ", "sector": "Communication Services"},
            {"ticker": "GOOG", "name": "Alphabet Inc.", "sector": "Communication Services"},
            {"ticker": "META", "name": "Meta", "sector": "Communication Services"},
            {"ticker": "TTD", "name": "The Trade Desk", "sector": "Communication Services"},
            {"ticker": "BLK", "name": "BlackRock", "sector": "Financials"},
            {"ticker": "JPM", "name": "JPMorgan Chase", "sector": "Financials"},
            {"ticker": "GS", "name": "Goldman Sachs", "sector": "Financials"},
            {"ticker": "BAC", "name": "Bank of America", "sector": "Financials"},
            {"ticker": "WFC", "name": "Wells Fargo", "sector": "Financials"},
            {"ticker": "C", "name": "Citigroup", "sector": "Financials"},
            {"ticker": "V", "name": "Visa", "sector": "Financials"}
        ]
        self.saveToJson()

    def saveToJson(self, filename='companyData.json'):
        with open(filename, 'w') as file:
            json.dump({"companies": self.companies}, file, indent=4)
    

    def loadCompTick(self, filename='companyData.json'):
        """Load company data from json file and return it as a dictionary with company name as key and ticker as value"""
        with open(filename, 'r') as file:
            data = json.load(file)['companies']
        return {company['name']: company['ticker'] for company in data}
    
    def convTickersToName(self, tickers):
        """Convert a list of tickers to a list of company names"""
        with open('companyData.json', 'r') as file:
            data = json.load(file)['companies']
        names= [company['name'] for company in data if company['ticker'] in tickers]
        return names
    
    def searchCompany(self, keyword):
        """Search for a company by name or ticker"""
        with open('companyData.json', 'r') as file:
            data = json.load(file)['companies']
        keyword = keyword.lower().strip()
        if keyword == "":
            return []
        results = [company for company in data if keyword in company['name'].lower() or keyword in company['ticker'].lower()]
        return results
    
    def getSectors(self):
        """Return a set of all sectors"""
        with open('companyData.json', 'r') as file:
            data = json.load(file)['companies']
        sectors = set([company['sector'] for company in data])
        return sectors
    
    def getCompaniesInSector(self, sector, exclude=[]):
        """Return a list of companies in a sector"""
        recCompanies = []
        with open('companyData.json', 'r') as file:
            data = json.load(file)['companies']
            for company in data:
                if company['sector'] == sector and (not exclude or company['ticker'] not in exclude) :
                    recCompanies.append(company['ticker'])
        random.shuffle(recCompanies)
        return recCompanies[:8]
    
    def getSecFollowed(self, compTickers):
        """Return a tuple of sets of sectors followed and not followed by the user"""
        followedSectors = set()
        allsec = set()
        with open('companyData.json', 'r') as file:
            data = json.load(file)['companies']
        for comp in data:
            allsec.add(comp['sector'])
            if comp['ticker'] in compTickers:
                followedSectors.add(comp['sector'])
        unfollowedSectors = allsec - followedSectors
        return followedSectors, unfollowedSectors

    
    def getRecCompanies(self, compTickers):
        """Return a list of recommended companies based on the sectors followed by the user"""
        followedSectors,unfollowedSectors = self.getSecFollowed(compTickers)
        recCompanies = []
        if followedSectors:
            for sector in followedSectors:
                recCompanies.extend(self.getCompaniesInSector(sector, exclude=compTickers))
        if recCompanies:
            return recCompanies[:3]
        else:
            for sector in unfollowedSectors:
                recCompanies.extend(self.getCompaniesInSector(sector))
                random.shuffle(recCompanies)
        return recCompanies[:3]