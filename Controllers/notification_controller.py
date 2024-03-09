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
        await self.model.notification_manager.save_latest_data()
        latest_data = self.model.notification_manager.get_latest_data()
        try:
            async with aiohttp.ClientSession() as session:
                for comp in comps_following:
                    await self.model.current_info_model.update(session, comp)
                    await self.model.current_news_model.update(session, comp)
                    if self.model.current_info_model.get_price(comp) != (latest_data.get(comp,{}).get('price') if latest_data.get(comp,{}).get('price') is not None 
                                                                         else self.model.current_info_model.get_price(comp)):
                        change = 'increased' if self.model.current_info_model.get_price(comp) > (latest_data.get(comp,{}).get('price')) else 'decreased'
                        self.show_notification(f'{comp}', f'price {change} from {self.model.current_info_model.get_price(comp)} to {self.model.current_info_model.get_price(comp)}')
                    if len(self.model.current_news_model.get_urls(comp)):
                        if self.model.current_news_model.get_urls(comp)[0] != (latest_data.get(comp,{}).get('url')if latest_data.get(comp,{}).get('url') is not None 
                                                                               else self.model.current_info_model.get_urls(comp)[0]):
                            self.show_notification(f'{comp}','new article')
            await self.model.notification_manager.save_latest_data()
        except aiohttp.ClientError as e:
            print("Client error:", e)
        except Exception as e:
            print("An unexpected error occurred:", e)

