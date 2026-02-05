#!/usr/bin/env python3
"""
Working Sentiment Analyzer - Simplified and Reliable
Optimized for real-time tweet processing
"""

import re
import math
from datetime import datetime

class WorkingSentimentAnalyzer:
    def __init__(self):
        # Enhanced sentiment word lists
        self.positive_words = {
            'good', 'great', 'excellent', 'amazing', 'awesome', 'fantastic', 'wonderful',
            'love', 'like', 'enjoy', 'happy', 'pleased', 'satisfied', 'delighted',
            'perfect', 'best', 'brilliant', 'outstanding', 'superb', 'magnificent',
            'positive', 'success', 'win', 'beautiful', 'incredible', 'marvelous',
            'thrilled', 'excited', 'joy', 'cheerful', 'glad', 'optimistic',
            'benefit', 'advantage', 'progress', 'improvement', 'achievement',
            'python', 'machinelearning', 'datascience', 'ai', 'tech', 'innovation',
            'breakthrough', 'revolutionary', 'game-changer', 'transformative'
        }
        
        self.negative_words = {
            'bad', 'terrible', 'awful', 'horrible', 'disgusting', 'hate', 'dislike',
            'angry', 'frustrated', 'annoyed', 'disappointed', 'sad', 'depressed',
            'worst', 'poor', 'failure', 'fail', 'broken', 'useless', 'worthless',
            'negative', 'problem', 'issue', 'bug', 'error', 'mistake', 'wrong',
            'difficult', 'hard', 'impossible', 'struggle', 'challenge', 'obstacle',
            'concern', 'worry', 'anxiety', 'stress', 'pressure', 'overwhelmed',
            'slow', 'expensive', 'complicated', 'confusing', 'outdated', 'legacy'
        }
        
        # Intensifiers
        self.intensifiers = {
            'very': 1.5, 'extremely': 2.0, 'really': 1.3, 'so': 1.4, 'too': 1.2,
            'absolutely': 1.8, 'completely': 1.7, 'totally': 1.6, 'incredibly': 1.9,
            'highly': 1.5, 'seriously': 1.4, 'particularly': 1.3, 'especially': 1.3
        }
        
        # Negation words
        self.negation_words = {
            'not', 'no', 'never', 'none', 'nothing', 'neither', 'nowhere',
            'nobody', 'cannot', "can't", "won't", "don't", "didn't", "doesn't",
            "isn't", "aren't", "wasn't", "weren't", "shouldn't", "couldn't",
            "wouldn't", "mustn't", "mightn't", "needn't"
        }
        
        # Stop words for filtering
        self.stop_words = {
            'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', 'your',
            'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she',
            'her', 'hers', 'herself', 'it', 'its', 'itself', 'they', 'them', 'their',
            'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this', 'that',
            'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an',
            'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until', 'while', 'of',
            'at', 'by', 'for', 'with', 'through', 'during', 'before', 'after', 'above',
            'below', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again',
            'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how',
            'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some',
            'such', 'only', 'own', 'same', 'so', 'than', 'too', 'very'
        }
    
    def preprocess_text(self, text):
        """Clean and preprocess text"""
        if not text:
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'https?://\S+|www\.\S+', '', text)
        
        # Remove mentions and hashtags symbols but keep the text
        text = re.sub(r'[@#]', '', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Remove special characters but keep letters, numbers, and basic punctuation
        text = re.sub(r'[^\w\s.,!?;:]', ' ', text)
        
        return text
    
    def tokenize(self, text):
        """Split text into tokens"""
        return text.split()
    
    def analyze_sentiment(self, text):
        """Analyze sentiment of text"""
        try:
            if not text:
                return self._neutral_sentiment()
            
            # Preprocess
            clean_text = self.preprocess_text(text)
            tokens = self.tokenize(clean_text)
            
            if not tokens:
                return self._neutral_sentiment()
            
            # Initialize scores
            positive_score = 0.0
            negative_score = 0.0
            neutral_score = 0.0
            
            # Track negation and intensification
            negation_active = False
            intensifier_multiplier = 1.0
            
            for i, token in enumerate(tokens):
                # Check for negation
                if token in self.negation_words:
                    negation_active = True
                    continue
                
                # Check for intensifiers
                if token in self.intensifiers:
                    intensifier_multiplier = self.intensifiers[token]
                    continue
                
                # Check sentiment words
                if token in self.positive_words:
                    score = 1.0 * intensifier_multiplier
                    if negation_active:
                        score = -score * 0.8  # Negated positive becomes negative
                    positive_score += score
                
                elif token in self.negative_words:
                    score = 1.0 * intensifier_multiplier
                    if negation_active:
                        score = -score * 0.8  # Negated negative becomes positive
                    negative_score += score
                
                else:
                    # Neutral words contribute slightly to neutral score
                    if token not in self.stop_words and len(token) > 2:
                        neutral_score += 0.1
                
                # Reset modifiers after using them
                if token not in self.intensifiers and token not in self.negation_words:
                    intensifier_multiplier = 1.0
                    if i > 0 and tokens[i-1] not in self.negation_words:
                        negation_active = False
            
            # Normalize scores
            total_words = len([t for t in tokens if t not in self.stop_words])
            if total_words > 0:
                positive_score = positive_score / total_words
                negative_score = negative_score / total_words
                neutral_score = neutral_score / total_words
            
            # Calculate compound score
            compound = positive_score - negative_score
            
            # Determine sentiment
            if compound > 0.1:
                sentiment = 'positive'
            elif compound < -0.1:
                sentiment = 'negative'
            else:
                sentiment = 'neutral'
            
            # Calculate confidence
            confidence = max(abs(compound), 0.5)
            if sentiment == 'neutral':
                confidence = max(1 - abs(compound), 0.5)
            
            # Normalize scores to sum to 1
            total = positive_score + negative_score + neutral_score
            if total > 0:
                positive_score /= total
                negative_score /= total
                neutral_score /= total
            else:
                positive_score = negative_score = neutral_score = 0.33
            
            return {
                'sentiment': sentiment,
                'confidence': min(confidence, 0.95),
                'positive_score': positive_score,
                'negative_score': negative_score,
                'neutral_score': neutral_score,
                'compound': compound
            }
            
        except Exception as e:
            print(f"Error analyzing sentiment: {e}")
            return self._neutral_sentiment()
    
    def _neutral_sentiment(self):
        """Return neutral sentiment for empty/invalid input"""
        return {
            'sentiment': 'neutral',
            'confidence': 0.5,
            'positive_score': 0.33,
            'negative_score': 0.33,
            'neutral_score': 0.34,
            'compound': 0.0
        }
