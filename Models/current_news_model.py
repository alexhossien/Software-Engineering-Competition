"""Obtains current news for companies"""
import json
import time
import asyncio
import aiohttp

from Models.viewedModel import viewedModel


class CurrentNews(viewedModel):
    """Class for obtaining current news information."""
    __api_key = 'I1ZPGZT3TBFALW8H'
    __cache_file = 'news_cache.json'
    __cache = {}
    __cache_expiry = 60 * 60

    def __init__(self):
        super().__init__()
        try:
            with open(self.__cache_file, 'r', encoding="utf-8") as f:
                self.__cache = json.load(f)
        except FileNotFoundError:
            self.__cache = {}

    async def update(self, session: aiohttp.ClientSession, symbol: str, limit=10):
        """Get the current news for the specified ticker symbol asynchronously."""
        try:
            # If cache not expired, retrieve from cache
            if (symbol in self.__cache and
                self.__cache_expiry + self.__cache[symbol]['timestamp'] > time.time()):
                return

            async with session.get('https://www.alphavantage.co/'
                                   + 'query?function=NEWS_SENTIMENT'
                                   + f'&tickers={symbol}&apikey={self.__api_key}') as response:
                rsJson = await response.json()
                if response.status == 200:
                    self.__cache[symbol] = {'data': (rsJson.get('feed', []))[:10],
                                            'timestamp': time.time()}
                    # Save cache to file
                    self._save_cache()
                elif response.status == 429:
                    print('API request limit reached')
                else:
                    print('Error requesting data')
        except aiohttp.ClientError as e:
            print(f"Error requesting data, {e}")
        except asyncio.TimeoutError as e:
            print(f"Timeout error: {e}")
        except ValueError as e:
            print(f"Data error, {e}")

    def _save_cache(self):
        """Save cache to JSON file."""
        try:
            with open(self.__cache_file, 'w', encoding='utf-8') as f:
                json.dump(self.__cache, f)
        except Exception as e:
            print(f"Error saving cache to file: {e}")


    def get_titles(self, symbol: str) -> list:
        """Get list of titles for the 10 most recent articles for the given symbol"""
        try:
            return [article.get('title', 'No title') for article in self.__cache.get(symbol, {}).get('data', [])]
        except Exception as e:
            print(f"Error retrieving titles for {symbol}: {e}")
            return []

    def get_summaries(self, symbol: str) -> list:
        """Get list of summaries for the 10 most recent articles for the given symbol"""
        try:
            return [article.get('summary', 'No summary available') for article in
                    self.__cache.get(symbol, {}).get('data', [])]
        except Exception as e:
            print(f"Error retrieving summaries for {symbol}: {e}")
            return []

    def get_urls(self, symbol: str) -> list:
        """Get list of urls for the 10 most recent articles for the given symbol"""
        try:
            return [article.get('url', '') for article in self.__cache.get(symbol, {}).get('data', [])]
        except Exception as e:
            print(f"Error retrieving URLs for {symbol}: {e}")
            return []

    def get_sources(self, symbol: str) -> list:
        """Get list of sources for the 10 most recent articles for the given symbol"""
        try:
            return [article.get('source', 'Unknown source') for article in self.__cache.get(symbol, {}).get('data', [])]
        except Exception as e:
            print(f"Error retrieving sources for {symbol}: {e}")
            return []

    def get_times_published(self, symbol: str) -> list:
        """Get list of times published for the 10 most recent articles for the given symbol"""
        try:
            return [article.get('time_published', 'Unknown') for article in
                    self.__cache.get(symbol, {}).get('data', [])]
        except Exception as e:
            print(f"Error retrieving times published for {symbol}: {e}")
            return []

    # def format_articles(self, news):
    #     """process the news data and return the attributes of the news."""
    #     all_articles = []
    #     if news:
    #         for article in news:
    #             article_data = {
    #                 "title": article.get('title'),
    #                 "summary": article.get('summary', 'No summary available.'),
    #                 "url": article.get('url'),
    #                 "source": article.get('source'),
    #                 "published": article.get('published'),
    #             }
    #             # print(article_data)
    #             all_articles.append(article_data)
    #     else:
    #         print('No news available')
    #     return all_articles

    # async def fetch_news_continous(self, tickers,interval_secs = 60, topics=None):
    #     """Continously fetch news for the specified ticker symbol."""
    #     async with aiohttp.ClientSession() as session:
    #         while True:
    #             news = await self.update(session,tickers, topics)
    #             if news:
    #                 articles = self.format_articles(news)
    #                 # self.print_articles(articles)
    #             else:
    #                 print('No news available')
    #             await asyncio.sleep(interval_secs)

    # def print_articles(self, articles):
    #     """Print the articles to the console."""
    #     for article in articles:
    #         print(f"Title: {article['title']}")
    #         print(f"Summary: {article['summary']}")
    #         print(f"URL: {article['url']}")
    #         print(f"Source: {article['source']}")
    #         print(f"Published: {article['published']}")
    #         print("\n")
    #     print(f"Fetched {len(articles)} articles.")
    #     print("\n")
    #     print("\n")


# async def main():
#     """Main function to fetch news for the specified ticker symbol."""
#     fetch_news = CurrentNews()
#     #TODO - change the tickers to the clients ticker symbol
#     tickers = "AAPL" 
#     await fetch_news.fetch_news_continous(tickers)


# if __name__ == "__main__":
#     asyncio.run(main())
