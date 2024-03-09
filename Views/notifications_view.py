"""View for notification system"""
from plyer import notification

class NotificationsView:
    """Class for notification system view"""

    def send_notification(self, title, message):
        """send notification"""
        notification.notify(
            title=title,
            message=message,
    )
