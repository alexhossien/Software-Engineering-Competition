import json
from newspaper import Article
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk
from pathlib import Path

class SentimentAnalyser:
    """Class for analysing sentiment."""
    __cache = {}    # If we want a local cache, it can be implemented
    cache_file = Path("./news/sentiment_cache.json")

    # **IMPORTANT**: needs to be run (on launch of the app?) to enable the sentiment analysis to work
    @staticmethod
    def download_nltk_resources():
        try:
            nltk.data.find('tokenizers/punkt')  # Check for punkt tokenizer
        except LookupError:
            #print("Downloading NLTK punkt tokenizer models")
            nltk.download('punkt')
            #print("Download complete")
        try:
            nltk.data.find('sentiment/vader_lexicon') # Using vader
        except LookupError:
            #print("Downloading NLTK vader_lexicon")
            nltk.download('vader_lexicon')
            #print("Download complete")

    @staticmethod
    def load_cache():
        """Loads the content of the JSON file."""
        if SentimentAnalyser.cache_file.exists():
            with open(SentimentAnalyser.cache_file, "r") as file:
                return json.load(file)
        else:
            return {}

    @staticmethod
    def save_cache(cache):
        """Saves the content of the JSON file."""
        with open(SentimentAnalyser.cache_file, "w") as file:
            json.dump(cache, file)
    
    @staticmethod
    def clear_cache():
        """Clears the content of the JSON file."""
        empty_cache = {}  # empty
        with open(SentimentAnalyser.cache_file, "w") as file:
            json.dump(empty_cache, file)
        #print("Cache cleared.")

    @staticmethod
    def process_article(url):
        """Takes the relevant text from the article."""
        # Check if the article is in the cache.
        cache = SentimentAnalyser.load_cache() 
        
        # This is unreachable after I refactored.
        if url in cache:
           #print("URL sentiment already processed.")
            return None  # No need to process the article

        # Get article content
        article = Article(url)
        
        # Mimic browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)' \
                            'chrome/58.0.3029.110 Safari/537.3'
        }
        article.config.browser_user_agent = headers['User-Agent']
        
        # Get the text from the article
        try:
            article.download()
            article.parse()
            article.nlp()
            return article.summary
        except Exception as e:
            print(f"Error downloading article: {e}")
            return None

    @staticmethod
    def get_sentiment(url):
        "Gets sentiment score of article."
        cache = SentimentAnalyser.load_cache()

        if url in cache:
            #print("Fetching sentiment from file cache")
            return cache[url]

        article_text = SentimentAnalyser.process_article(url)

        sia = SentimentIntensityAnalyzer()
        score = sia.polarity_scores(article_text)['compound'] if article_text is not None else 404
        cache[url] = score
        SentimentAnalyser.save_cache(cache)
        return score


    @staticmethod
    def phrase_generator(score):
        "Converts score to easy to undestand phrase."
        if score <= -0.55:
            return "Highly Negative Perception"
        elif score <= -0.25:
            return "Somewhat Negative Perception"
        elif score < 0.25:
            return "Neutral Perception"
        elif score < 0.55:
            return "Somewhat Positive Perception"
        elif score >= 0.55 and score <= 1:
            return "Highly Positive Perception"
        else:
            return "No Sentiment Score Available"
