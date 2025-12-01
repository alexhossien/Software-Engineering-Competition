import aiohttp
import asyncio
import os


class current_news:
    """Class for obtaining current news information."""
    # API key is loaded from environment; defaults to 'demo' for safety in development.
    __api_key = os.getenv("ALPHAVANTAGE_API_KEY", "demo")
    __data = {}

    async def get_news(self,session, tickers, sort = "LATEST", limit = 10):
        """Get the current news for the specified ticker symbol asynchronously."""
        try:
            async with session.get(f'https://www.alphavantage.co/query?function=NEWS_SENTIMENT&tickers={tickers}&apikey={self.__api_key}') as response:
                if response.status == 200:
                    self.__data = await response.json()
                    articles = self.__data.get('feed', [])
                    return articles[:limit]
                elif response.status == 429:
                    print('API request limit reached')
                    return None
                else:
                    print('Error requesting data')
                    return None 
        except aiohttp.ClientError as e:
            print(f"Error requesting data, {e}")
        except ValueError as e:
            print(f"data error, {e}")
        except Exception as e:
            print(f"Error, {e}")
        return None
            
    
    def format_articles(self, news):
        """process the news data and return the attributes of the news."""
        all_articles = []
        if news:
            for article in news:
                article_data = {
                    "title": article.get('title'),
                    "summary": article.get('summary', 'No summary available.'),
                    "url": article.get('url'),
                    "source": article.get('source'),
                    "published": article.get('published'),
                }
                # print(article_data)
                all_articles.append(article_data)
        else:
            print('No news available')
        return all_articles
    
    async def fetch_news_continous(self, tickers,interval_secs = 60, topics=None):
        """Continously fetch news for the specified ticker symbol."""
        async with aiohttp.ClientSession() as session:
            while True:
                news = await self.get_news(session,tickers, topics)
                if news:
                    articles = self.format_articles(news)
                    # self.print_articles(articles)
                else:
                    print('No news available')
                await asyncio.sleep(interval_secs)
    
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
    
async def main():
    """Main function to fetch news for the specified ticker symbol."""
    fetch_news = current_news()
    #TODO - change the tickers to the clients ticker symbol
    tickers = "AAPL" 
    await fetch_news.fetch_news_continous(tickers)
    
if __name__ == "__main__":
    asyncio.run(main())



