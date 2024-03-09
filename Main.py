import asyncio
import threading
from Controllers.Controller import Controller
from Views.Main import View
from Models.Model import Model

async def check_and_send_notification_loop(controller):
    while True:
        await controller.notificationController.check_and_send_notification()
        await asyncio.sleep(60)  # Adjust the interval as needed

def run_event_loop(controller):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(check_and_send_notification_loop(controller))
    loop.close()

# System initializer
def main():
    view = View()
    model = Model()
    controller = Controller(view, model)

    # Create a thread for running the event loop
    event_loop_thread = threading.Thread(target=run_event_loop, args=(controller,), daemon=True)
    event_loop_thread.start()

    # Start the main controller
    controller.start()

if __name__ == "__main__":
    main()
