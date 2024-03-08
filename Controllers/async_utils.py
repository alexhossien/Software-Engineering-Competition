import threading
import asyncio
from functools import partial

def run_async(func, *args):
    def run():
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        coroutine =func(*args)
        loop.run_until_complete(asyncio.ensure_future(coroutine))
        loop.close()
    threading.Thread(target=run).start()