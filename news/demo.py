import requests
import threading
import time

class CurrentNews:
    """Class for obtaining current news information."""
    __api_key = 'demo'  # TODO: Change key to real key in production code

    def get_news(self, tickers=None, topics=None, time_from=None, time_to=None, sort="LATEST", limit=10):
        """Get the current news for the specified ticker symbol synchronously."""
        variables = {
            "function": "NEWS_SENTIMENT",
            "apikey": self.__api_key,
            "sort": sort,
            "limit": limit
        }

        # Optional parameters
        if tickers:
            variables["tickers"] = tickers
        if topics:
            variables["topics"] = topics
        if time_from:
            variables["time_from"] = time_from
        if time_to:
            variables["time_to"] = time_to

        response = requests.get('https://www.alphavantage.co/query', params=variables)
        if response.status_code == 200:
            self.__data = response.json()
            news_articles = self.__data.get('feed', [])
            news_ = self.get_news_articles(news_articles)
            return news_[:limit]
        else:
            print('Error requesting data:', response.status_code)
            return None

    def get_news_articles(self, news):
        """Process the news data and return the attributes of the news."""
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
                all_articles.append(article_data)
        else:
            print('No news available')
        return all_articles

    def fetch_news_continuous(self, tickers=None, interval_secs=60, topics=None):
        """Function that actually fetches the news continuously."""
        while True:
            news = self.get_news(tickers, topics)
            if news:
                articles = self.get_news_articles(news)
                # Process or display articles here
                print(f"Fetched {len(articles)} articles.")
            else:
                print('No news available')
            time.sleep(interval_secs)

    def start_fetching_news_continuous(self, tickers=None, interval_secs=60, topics=None):
        """Start the continuous news fetching in a separate thread."""
        thread = threading.Thread(target=self.fetch_news_continuous, args=(tickers, interval_secs, topics))
        thread.daemon = True  # Daemon threads are shut down when the main program exits
        thread.start()

# Example usage
if __name__ == "__main__":
    news_fetcher = CurrentNews()
    tickers = "IBM"  # Example ticker, replace with the actual ticker symbol as needed
    news = news_fetcher.start_fetching_news_continuous(tickers)
    print(news)
