"""Model for the notification system"""
import json
import aiohttp
from Models.viewedModel import viewedModel
from Models.companyData import CompanyData
from Models.current_info_model import CurrentInfo
from Models.current_news_model import CurrentNews

class NotificationManager(viewedModel):
    """Class for managing notifications"""

    async def save_latest_data(self):
        cache_file = 'latest_data.json'
        cache = {}
        currentInfo = CurrentInfo()
        currentNews = CurrentNews()
        companyData = CompanyData()
        try:
            async with aiohttp.ClientSession() as session:
                for company in companyData.companies:
                    await currentInfo.update(session, company.get('ticker',''))
                    await currentNews.update(session, company.get('ticker',''))
                    price = currentInfo.get_price(company.get('ticker',''))
                    urls = currentNews.get_urls(company.get('ticker',''))
                    url = urls[0] if urls else None
                    cache[company.get('ticker','')] = {'price': price, 'url': url}
            with open(cache_file, 'w', encoding='utf-8') as f:
                json.dump(cache, f, indent=4)
        except aiohttp.ClientError as e:
            print("Client error:", e)
        except Exception as e:
            print("An unexpected error occurred:", e)


    def get_latest_data(self):
        cache_file = 'latest_data.json'
        try:
            with open(cache_file, 'r', encoding='utf-8') as f:
                cache = json.load(f)
        except FileNotFoundError:
            cache = {}
        return cache
