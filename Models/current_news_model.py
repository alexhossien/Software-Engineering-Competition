"""Obtains current news for companies"""
import time
import asyncio
import aiohttp

from Models.viewedModel import viewedModel


class CurrentNews(viewedModel):
    """Class for obtaining current news information."""
    __api_key = 'I1ZPGZT3TBFALW8H'
    __cache = {}
    __cache_expiry = 60 * 60

    async def update(self, session: aiohttp.ClientSession, symbol: str, limit = 10):
        """Get the current news for the specified ticker symbol asynchronously."""
        try:
            # if cache not expired, retrieve from cache
            if (symbol in self.__cache and
            self.__cache_expiry + self.__cache[symbol]['timestamp'] > time.time()):
                return
            async with session.get('https://www.alphavantage.co/'
                                   + 'query?function=NEWS_SENTIMENT'
                                   + f'&tickers={symbol}&apikey={self.__api_key}') as response:
                rsJson = await response.json()
                if response.status == 200:
                    self.__cache[symbol] = {'data': (rsJson.get('feed',[]))[:10],
                                            'timestamp': time.time()}
                elif response.status == 429:
                    print('API request limit reached')
                else:
                    print('Error requesting data')
        except aiohttp.ClientError as e:
            print(f"Error requesting data, {e}")
        except asyncio.TimeoutError as e:
            print(f"Timeout error: {e}")
        except ValueError as e:
            print(f"data error, {e}")

    def get_titles(self, symbol: str) -> list:
        """Get list of titles for the 10 most recent articles for the given symbol"""
        titles = []
        for i in range(len(self.__cache.get(symbol,{}).get('data'))):
            titles.append(self.__cache.get(symbol,{})
                          .get('data',{})[i].get('title'))
        return titles

    def get_summaries(self, symbol: str) -> list:
        """Get list of summaries for the 10 most recent articles for the given symbol"""
        summaries = []
        for i in range(len(self.__cache.get(symbol,{}).get('data'))):
            summaries.append(self.__cache.get(symbol,{})
                          .get('data',{})[i].get('summary','no summary available'))
        return summaries

    def get_urls(self, symbol: str) -> list:
        """Get list of urls for the 10 most recent articles for the given symbol"""
        urls = []
        for i in range(len(self.__cache.get(symbol,{}).get('data'))):
            urls.append(self.__cache.get(symbol,{})
                          .get('data',{})[i].get('url'))
        return urls

    def get_sources(self, symbol: str) -> list:
        """Get list of sources for the 10 most recent articles for the given symbol"""
        sources = []
        for i in range(len(self.__cache.get(symbol,{}).get('data'))):
            sources.append(self.__cache.get(symbol,{})
                          .get('data',{})[i].get('source'))
        return sources

    def get_times_published(self, symbol: str) -> list:
        """Get list of times published for the 10 most recent articles for the given symbol"""
        times_published = []
        for i in range(len(self.__cache.get(symbol,{}).get('data'))):
            times_published.append(self.__cache.get(symbol,{})
                            .get('data',{})[i].get('time_published'))
        return times_published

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
