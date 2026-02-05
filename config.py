import os
from dotenv import load_dotenv

load_dotenv()

# Twitter API Configuration
TWITTER_BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAABFN7AEAAAAAZtMaV%2FmccMLIR6G9hoFjH%2BeWgC4%3Dk6yTEMZRRZECuZomuJl5rWANHChMfl8V4peBZruBwzdvBXIjmz"
TWITTER_API_KEY = "W4FKE22eDjNgcmrjvKdR7DaCe"
TWITTER_API_SECRET = "1NuRBoZSBDbFSsCDwWJdKbCDLdptlHNIv1HxHgmvCx0tFE1Eqm"
TWITTER_ACCESS_TOKEN = "2011023676662247424-CRO7MukznOZ6fchjn2PqVctChxtXya"
TWITTER_ACCESS_SECRET = "sVqqNOfDQvs8IePpjLm4fcjy5orkbUhjZJSAYFeXJIxIP"

# Tracking Configuration
DEFAULT_HASHTAGS = ["python", "machinelearning", "datascience", "ai", "tech"]
TRACKED_LANGUAGES = ["en"]
MAX_TWEETS_PER_MINUTE = 100
TWEET_STORAGE_LIMIT = 1000

# Sentiment Analysis Configuration
SENTIMENT_THRESHOLD = {
    "positive": 0.05,
    "negative": -0.05,
    "neutral": 0.0
}

# Dashboard Configuration
DASHBOARD_PORT = 8050
UPDATE_INTERVAL = 2000  # milliseconds
CHART_HISTORY_LIMIT = 100

# Redis Configuration (for temporary storage)
REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0
REDIS_TTL = 3600  # 1 hour

# Data Processing Configuration
MIN_TWEET_LENGTH = 10
MAX_TWEET_LENGTH = 280
SPAM_KEYWORDS = ["spam", "bot", "fake", "scam", "advertisement"]
RETWEET_PATTERN = r"^RT\s+"

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FILE = "sentiment_analysis.log"
