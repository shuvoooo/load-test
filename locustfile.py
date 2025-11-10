from locust import HttpUser, task, between
import random

class BingLoadTestUser(HttpUser):
    """
    Locust user class for load testing Bing search engine.
    Simulates user behavior including searches and page navigation.
    """
    
    # Wait time between tasks (in seconds)
    wait_time = between(1, 5)
    
    # Base URL for Bing
    host = "https://www.bing.com"
    
    # Sample search queries
    search_queries = [
        "weather",
        "news today",
        "python programming",
        "machine learning",
        "artificial intelligence",
        "cloud computing",
        "web development",
        "data science",
        "locust load testing",
        "performance testing"
    ]
    
    def on_start(self):
        """Called when a simulated user starts"""
        self.client.verify = True
        
    @task(3)
    def search_query(self):
        """Simulate a search query - weighted higher (3x)"""
        query = random.choice(self.search_queries)
        self.client.get(
            "/search",
            params={"q": query},
            name="/search?q=[query]"
        )
    
    @task(1)
    def homepage(self):
        """Visit Bing homepage"""
        self.client.get("/", name="/homepage")
    
    @task(1)
    def images_search(self):
        """Search for images"""
        query = random.choice(self.search_queries)
        self.client.get(
            "/images/search",
            params={"q": query},
            name="/images/search?q=[query]"
        )
    
    @task(1)
    def news_search(self):
        """Search for news"""
        query = random.choice(self.search_queries)
        self.client.get(
            "/news/search",
            params={"q": query},
            name="/news/search?q=[query]"
        )

class BingWebUser(HttpUser):
    """
    Alternative user class with different behavior pattern.
    Simulates less frequent, more focused searches.
    """
    
    wait_time = between(2, 8)
    host = "https://www.bing.com"
    
    search_queries = [
        "how to",
        "what is",
        "where is",
        "when did",
        "why does"
    ]
    
    @task
    def focused_search(self):
        """Perform a focused search with a specific query pattern"""
        base_query = random.choice(self.search_queries)
        topic = random.choice(["Python", "JavaScript", "AI", "cloud", "security"])
        query = f"{base_query} {topic}"
        
        self.client.get(
            "/search",
            params={"q": query},
            name="/search?q=[focused_query]"
        )