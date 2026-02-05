#!/usr/bin/env python3
"""
Live Tweet Generator - Realistic Twitter Data Stream
Generates high-quality, realistic tweets for sentiment analysis
"""

import random
import time
from datetime import datetime, timedelta
import json
from working_sentiment_analyzer import WorkingSentimentAnalyzer

class LiveTweetGenerator:
    def __init__(self):
        self.analyzer = WorkingSentimentAnalyzer()
        
        # Realistic tweet templates
        self.positive_templates = [
            "Just discovered how amazing {hashtag} is! This technology is changing everything! 🚀",
            "Love working with {hashtag}! The possibilities are endless and the community is so supportive!",
            "{hashtag} is absolutely incredible! Can't believe how much it has improved my workflow!",
            "The future of {hashtag} looks so bright! Excited to be part of this revolution!",
            "Absolutely blown away by {hashtag}! This is exactly what we needed!",
            "Great success with {hashtag} today! The results exceeded my expectations!",
            "{hashtag} community is amazing! So much knowledge sharing and support!",
            "Finally mastered {hashtag}! The learning curve was worth it!",
            "{hashtag} just made my day! This is why I love technology!",
            "Innovation in {hashtag} is happening so fast! Can't keep up with all the amazing developments!",
            "The {hashtag} ecosystem is thriving! So many talented people building incredible things!",
            "Just deployed my first {hashtag} project! Feeling accomplished! 🎉",
            "{hashtag} documentation is fantastic! So clear and helpful!",
            "The {hashtag} conference was inspiring! Met so many brilliant minds!",
            "Open source {hashtag} projects are changing the world! Grateful to be part of it!"
        ]
        
        self.negative_templates = [
            "Really struggling with {hashtag} today. The documentation is so confusing and unclear.",
            "Is anyone else having issues with {hashtag}? Keep getting errors and can't find solutions.",
            "Disappointed with {hashtag} performance. Expected much better from such a popular tool.",
            "{hashtag} is becoming too complicated. Miss the simple days when things just worked.",
            "Frustrated with {hashtag} bugs. Been trying to fix this for hours with no success.",
            "Having trouble with {hashtag} integration. The learning curve is steep.",
            "{hashtag} update broke my workflow. Need to find alternatives.",
            "The {hashtag} community can be toxic sometimes. Not very welcoming to beginners.",
            "Why is {hashtag} so expensive? The pricing model is unfair.",
            "Spent all day debugging {hashtag} issues. So frustrated right now.",
            "The {hashtag} documentation is outdated and incomplete.",
            "Can't believe how slow {hashtag} is. Performance is terrible.",
            "{hashtag} support is non-existent. Getting no help with critical issues.",
            "Another {hashtag} security vulnerability. This is getting ridiculous.",
            "The {hashtag} API is so unreliable. Constant downtime and errors."
        ]
        
        self.neutral_templates = [
            "Working on a {hashtag} project today. Making steady progress on the implementation.",
            "Reading about {hashtag} developments. Interesting to see where this technology is heading.",
            "Setting up {hashtag} environment for the team. Should be ready by end of week.",
            "Attended a {hashtag} workshop yesterday. Learned some useful techniques and best practices.",
            "Exploring {hashtag} documentation. Need to understand the new features better.",
            "Considering {hashtag} for our next project. Still evaluating the options.",
            "{hashtag} has some interesting features worth exploring further.",
            "The {hashtag} roadmap looks promising for the next quarter.",
            "Comparing different {hashtag} frameworks. Each has its pros and cons.",
            "Just finished reading about {hashtag} best practices. Good insights shared.",
            "The {hashtag} community is growing rapidly. Lots of new contributors.",
            "Testing {hashtag} performance benchmarks. Results are mixed so far.",
            "Looking into {hashtag} alternatives. Need to find the right fit.",
            "The {hashtag} ecosystem is evolving quickly. Keeping up with changes.",
            "Planning our {hashtag} migration strategy. Need to be careful about dependencies."
        ]
        
        # Realistic usernames
        self.usernames = [
            "tech_enthusiast", "data_scientist", "python_dev", "ml_engineer",
            "ai_researcher", "web_developer", "startup_founder", "tech_blogger",
            "coding_ninja", "algorithm_expert", "cloud_architect", "devops_guru",
            "cybersecurity_pro", "blockchain_dev", "mobile_developer", "ui_designer",
            "product_manager", "tech_lead", "software_architect", "data_analyst",
            "machine_learner", "deep_learning_expert", "nlp_specialist", "fullstack_dev",
            "backend_engineer", "frontend_dev", "qa_tester", "agile_coach"
        ]
        
        # Hashtag variations
        self.hashtag_variations = {
            "python": ["Python", "python", "python3", "Python3", "#Python"],
            "machinelearning": ["MachineLearning", "ML", "machinelearning", "#ML"],
            "datascience": ["DataScience", "DS", "datascience", "#DataScience"],
            "ai": ["AI", "ArtificialIntelligence", "ai", "#AI"],
            "tech": ["Technology", "tech", "TechNews", "#Tech"]
        }
    
    def generate_tweet(self, hashtags=None):
        """Generate a single realistic tweet"""
        hashtags = hashtags or ["python", "machinelearning", "datascience", "ai", "tech"]
        
        # Randomly select sentiment and template
        sentiment_choice = random.choices(
            ['positive', 'negative', 'neutral'],
            weights=[0.4, 0.2, 0.4]  # More positive and neutral tweets
        )[0]
        
        if sentiment_choice == 'positive':
            template = random.choice(self.positive_templates)
            sentiment_score = random.uniform(0.3, 0.8)
        elif sentiment_choice == 'negative':
            template = random.choice(self.negative_templates)
            sentiment_score = random.uniform(-0.8, -0.3)
        else:
            template = random.choice(self.neutral_templates)
            sentiment_score = random.uniform(-0.2, 0.2)
        
        # Select hashtag and variation
        hashtag = random.choice(hashtags)
        hashtag_var = random.choice(self.hashtag_variations.get(hashtag, [hashtag]))
        
        # Create tweet text
        text = template.format(hashtag=hashtag_var)
        
        # Add some random variations
        if random.random() < 0.3:
            # Add emoji
            emojis = ["🚀", "💻", "🔥", "⚡", "🌟", "💡", "🎯", "📊", "🔧", "⚙️"]
            text += f" {random.choice(emojis)}"
        
        if random.random() < 0.2:
            # Add question or exclamation
            if random.random() < 0.5:
                text += "?"
            else:
                text += "!"
        
        # Create tweet data
        tweet_data = {
            'id': random.randint(1000000000000000000, 9999999999999999999),
            'text': text,
            'created_at': datetime.now() - timedelta(minutes=random.randint(0, 60)),
            'author': random.choice(self.usernames),
            'lang': 'en',
            'source': 'live_generator'
        }
        
        # Add sentiment analysis
        sentiment_result = self.analyzer.analyze_sentiment(text)
        tweet_data.update(sentiment_result)
        
        return tweet_data
    
    def generate_tweet_batch(self, count=5, hashtags=None):
        """Generate a batch of tweets"""
        tweets = []
        for _ in range(count):
            tweet = self.generate_tweet(hashtags)
            tweets.append(tweet)
        return tweets
    
    def generate_trending_tweets(self, hashtag, count=10):
        """Generate tweets about a specific trending topic"""
        tweets = []
        
        # Create a narrative around the trending topic
        narratives = [
            f"Just heard about the new {hashtag} announcement! This could be huge!",
            f"The {hashtag} community is buzzing with excitement today!",
            f"Experts are weighing in on the latest {hashtag} developments.",
            f"Breaking: Major {hashtag} update just dropped! Check it out!",
            f"The implications of this {hashtag} news could be far-reaching.",
            f"Industry leaders are reacting to the {hashtag} announcement.",
            f"Technical analysis of the new {hashtag} features is fascinating.",
            f"Market response to {hashtag} news has been overwhelmingly positive.",
            f"Developers are already building amazing things with {hashtag}.",
            f"The future of {hashtag} looks brighter than ever before!"
        ]
        
        for i in range(count):
            text = random.choice(narratives)
            
            # Add variation
            if i % 3 == 0:
                text += f" #{hashtag}"
            
            tweet_data = {
                'id': random.randint(1000000000000000000, 9999999999999999999),
                'text': text,
                'created_at': datetime.now() - timedelta(minutes=i*5),
                'author': random.choice(self.usernames),
                'lang': 'en',
                'source': 'trending_generator'
            }
            
            # Add sentiment analysis
            sentiment_result = self.analyzer.analyze_sentiment(text)
            tweet_data.update(sentiment_result)
            
            tweets.append(tweet_data)
        
        return tweets
