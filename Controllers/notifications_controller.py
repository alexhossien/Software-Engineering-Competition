"""Controller for the notification system"""
import json
import time
import aiohttp

class NotificationController:
    def __init__(self, view, model):
        self.model = model
        self.view = view

    def show_notification(self, title, message):
        self.view.notificationManager.send_notification(title, message)

    async def check_and_send_notification(self):
        current_user = self.model.loginAuth.getCurrentUser()
        comps_following = self.model.userFollowing.getUserFollowing(current_user)
        latest_data = self.model.notification_manager.get_latest_data()
        try:
            async with aiohttp.ClientSession() as session:
                for comp in comps_following:
                    await self.model.current_info_model.update(session, comp)
                    await self.model.current_news_model.update(session, comp)
                    
                    # Check if there is a new price or new article
                    if comp in latest_data:
                        previous_price = latest_data[comp].get('price')
                        previous_url = latest_data[comp].get('url')
                        
                        current_price = self.model.current_info_model.get_price(comp)
                        current_urls = self.model.current_news_model.get_urls(comp)
                        
                        # Check for price change
                        if previous_price is not None and current_price != previous_price:
                            change = 'increased' if current_price > previous_price else 'decreased'
                            self.show_notification(f'{comp}', f'Price {change} from {previous_price} to {current_price}')
                            time.sleep(2)
                        
                        # Check for new article
                        if current_urls and (not previous_url or current_urls[0] != previous_url):
                            self.show_notification(f'{comp}', 'New article')
                            time.sleep(2)
                    
                    await self.model.notification_manager.save_latest_data()      
        except aiohttp.ClientError as e:
            print("Client error:", e)
        except Exception as e:
            print("An unexpected error occurred:", e)  
