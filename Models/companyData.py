import json

class CompanyData:
    def __init__(self):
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
            {"ticker": "WBD", "name": "Warner Bros Discovery", "sector": "Communication Services"},
            {"ticker": "GOOGL", "name": "Alphabet Inc.", "sector": "Communication Services"},
            {"ticker": "FB", "name": "Facebook", "sector": "Communication Services"},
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
        with open('companyData.json', 'r') as file:
            data = json.load(file)['companies']
        keyword = keyword.lower().strip()
        if keyword == "":
            return []
        results = [company for company in data if keyword in company['name'].lower() or keyword in company['ticker'].lower()]
        return results