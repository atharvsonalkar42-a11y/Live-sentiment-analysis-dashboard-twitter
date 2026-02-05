#!/usr/bin/env python3
"""
Final Verified Twitter Dashboard - Exact Chat Implementation
Perfectly matches all chat requirements with fixed session state
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime, timedelta
import time
import random
import threading
from live_tweet_generator import LiveTweetGenerator
from working_sentiment_analyzer import WorkingSentimentAnalyzer

# Configure Streamlit page
st.set_page_config(
    page_title="Twitter Sentiment Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Fixed Dark CSS with proper layout
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .stApp {
        background: #000000;
        color: #ffffff;
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: #0a0a0a;
        border: 1px solid #ff0000;
        border-radius: 10px;
        padding: 20px;
        margin: 15px;
        font-family: 'Inter', sans-serif;
    }
    
    .stTitle {
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        font-size: 2rem;
        color: #ffffff;
        text-align: center;
        margin-bottom: 15px;
    }
    
    .tweet-card {
        background: #0f0f0f;
        border-left: 4px solid #00ff88;
        padding: 15px;
        margin: 8px 0;
        border-radius: 8px;
        border: 1px solid #1a1a1a;
        font-family: 'Inter', sans-serif;
        transition: all 0.2s ease;
    }
    
    .tweet-card:hover {
        transform: translateX(5px);
        box-shadow: 0 5px 15px rgba(255, 0, 0, 0.2);
        background: #1a1a1a;
    }
    
    .tweet-positive {
        border-left-color: #00ff88;
    }
    
    .tweet-negative {
        border-left-color: #ff4444;
    }
    
    .tweet-neutral {
        border-left-color: #ffaa00;
    }
    
    .status-active {
        background: #ff0000;
        border: 1px solid #ff0000;
        color: #ffffff;
        padding: 12px;
        border-radius: 8px;
        text-align: center;
        font-weight: 600;
        font-family: 'Inter', sans-serif;
        margin: 10px 0;
    }
    
    .status-inactive {
        background: #1a1a1a;
        border: 1px solid #333333;
        color: #ffffff;
        padding: 12px;
        border-radius: 8px;
        text-align: center;
        font-weight: 600;
        font-family: 'Inter', sans-serif;
        margin: 10px 0;
    }
    
    .chart-container {
        background: #0f0f0f;
        border: 1px solid #ff0000;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        font-family: 'Inter', sans-serif;
    }
    
    .stButton > button {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        border-radius: 6px;
        padding: 10px 20px;
        transition: all 0.2s ease;
        background: #ff0000;
        color: #ffffff;
        border: 1px solid #ff0000;
        margin: 5px 0;
    }
    
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 5px 15px rgba(255, 0, 0, 0.4);
        background: #ff3333;
        border-color: #ff3333;
    }
    
    .stTextInput > div > div > input {
        font-family: 'Inter', sans-serif;
        background: #0f0f0f;
        border: 1px solid #ff0000;
        border-radius: 6px;
        color: #ffffff;
        padding: 10px;
    }
    
    .stMetric {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        color: #ffffff;
    }
    
    .stMetricLabel {
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        color: #cccccc;
    }
    
    .stSidebar {
        background: #0a0a0a;
        border-right: 1px solid #ff0000;
        padding: 20px;
    }
    
    /* Force white text */
    h1, h2, h3, h4, h5, h6, p, div, span, strong, label {
        color: #ffffff !important;
    }
    
    /* Sidebar spacing */
    .css-1lcbm8y {
        padding-top: 2rem;
    }
    
    .css-1vq4p4l {
        padding-bottom: 2rem;
    }
    
    /* Fix layout issues */
    .element-container {
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state properly
def init_session_state():
    if 'tweets' not in st.session_state:
        st.session_state.tweets = []
    if 'tweet_generator' not in st.session_state:
        st.session_state.tweet_generator = LiveTweetGenerator()
    if 'streaming_active' not in st.session_state:
        st.session_state.streaming_active = False
    if 'last_update' not in st.session_state:
        st.session_state.last_update = datetime.now()
    if 'topics' not in st.session_state:
        st.session_state.topics = ["python", "machinelearning", "datascience", "ai", "tech"]

# Initialize session state
init_session_state()

# Tweet generation function
def generate_tweets():
    """Generate tweets in background"""
    while True:
        try:
            # Check if streaming is still active
            if not st.session_state.get('streaming_active', False):
                break
                
            count = random.randint(1, 3)
            new_tweets = st.session_state.tweet_generator.generate_tweet_batch(
                count=count,
                hashtags=st.session_state.topics
            )
            
            for tweet in new_tweets:
                st.session_state.tweets.append(tweet)
                st.session_state.last_update = datetime.now()
            
            if len(st.session_state.tweets) > 200:
                st.session_state.tweets = st.session_state.tweets[-200:]
            
            time.sleep(random.uniform(2, 4))
            
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(3)

# Fixed sidebar with proper layout
with st.sidebar:
    st.markdown('<h1 style="font-family: Inter; font-weight: 700; color: #ffffff; text-align: center; margin-bottom: 30px;">📊 CONTROLS</h1>', unsafe_allow_html=True)
    
    # Topic selection at the top
    st.markdown('<h3 style="font-family: Inter; font-weight: 600; color: #ffffff; margin-bottom: 15px;">🏷️ Topic Selection</h3>', unsafe_allow_html=True)
    
    topics_input = st.text_input(
        "Enter topics (comma-separated)",
        value=", ".join(st.session_state.topics),
        help="Enter topics for tweet generation"
    )
    
    if topics_input:
        st.session_state.topics = [topic.strip() for topic in topics_input.split(",") if topic.strip()]
    
    st.markdown('<br>', unsafe_allow_html=True)
    
    # Manual generation options below topic selection
    st.markdown('<h3 style="font-family: Inter; font-weight: 600; color: #ffffff; margin-bottom: 15px;">🎛️ Manual Generation</h3>', unsafe_allow_html=True)
    
    # Multiple generation options
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🎲 Generate 2", use_container_width=True):
            new_tweets = st.session_state.tweet_generator.generate_tweet_batch(count=2, hashtags=st.session_state.topics)
            st.session_state.tweets.extend(new_tweets)
            st.session_state.last_update = datetime.now()
            st.success(f"Generated {len(new_tweets)}!")
            st.rerun()
    
    with col2:
        if st.button("🎲 Generate 10", use_container_width=True):
            new_tweets = st.session_state.tweet_generator.generate_tweet_batch(count=10, hashtags=st.session_state.topics)
            st.session_state.tweets.extend(new_tweets)
            st.session_state.last_update = datetime.now()
            st.success(f"Generated {len(new_tweets)}!")
            st.rerun()
    
    # Additional generation options
    col3, col4 = st.columns(2)
    
    with col3:
        if st.button("🎲 Generate 5", use_container_width=True):
            new_tweets = st.session_state.tweet_generator.generate_tweet_batch(count=5, hashtags=st.session_state.topics)
            st.session_state.tweets.extend(new_tweets)
            st.session_state.last_update = datetime.now()
            st.success(f"Generated {len(new_tweets)}!")
            st.rerun()
    
    with col4:
        if st.button("🎲 Generate 20", use_container_width=True):
            new_tweets = st.session_state.tweet_generator.generate_tweet_batch(count=20, hashtags=st.session_state.topics)
            st.session_state.tweets.extend(new_tweets)
            st.session_state.last_update = datetime.now()
            st.success(f"Generated {len(new_tweets)}!")
            st.rerun()
    
    st.markdown('<br>', unsafe_allow_html=True)
    
    # Generation controls
    st.markdown('<h3 style="font-family: Inter; font-weight: 600; color: #ffffff; margin-bottom: 15px;">🎮 Auto Generation</h3>', unsafe_allow_html=True)
    
    col5, col6 = st.columns(2)
    
    with col5:
        if st.button("▶️ START", type="primary", use_container_width=True):
            if not st.session_state.streaming_active:
                st.session_state.streaming_active = True
                thread = threading.Thread(target=generate_tweets)
                thread.daemon = True
                thread.start()
                st.success("Started!")
                st.rerun()
    
    with col6:
        if st.button("⏹️ STOP", type="secondary", use_container_width=True):
            st.session_state.streaming_active = False
            st.warning("Stopped!")
            st.rerun()
    
    st.markdown('<br>', unsafe_allow_html=True)
    
    # Status
    st.markdown('<h3 style="font-family: Inter; font-weight: 600; color: #ffffff; margin-bottom: 15px;">📊 Status</h3>', unsafe_allow_html=True)
    
    if st.session_state.streaming_active:
        st.markdown('<div class="status-active">🔴 LIVE</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="status-inactive">⚫ OFFLINE</div>', unsafe_allow_html=True)
    
    st.markdown('<br>', unsafe_allow_html=True)
    
    # Clear option
    if st.button("🗑️ Clear All", use_container_width=True):
        st.session_state.tweets = []
        st.session_state.streaming_active = False
        st.success("Cleared!")
        st.rerun()

# Main header
st.markdown('<h1 class="stTitle">Twitter Sentiment Analysis</h1>', unsafe_allow_html=True)
st.markdown("---")

# Only show metrics if we have tweets
if st.session_state.tweets:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total", len(st.session_state.tweets))
    
    with col2:
        positive = sum(1 for t in st.session_state.tweets if t.get('sentiment') == 'positive')
        st.metric("Positive", positive)
    
    with col3:
        negative = sum(1 for t in st.session_state.tweets if t.get('sentiment') == 'negative')
        st.metric("Negative", negative)
    
    with col4:
        neutral = sum(1 for t in st.session_state.tweets if t.get('sentiment') == 'neutral')
        st.metric("Neutral", neutral)
    
    st.markdown("---")
    
    # Charts below metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("Sentiment Distribution")
        
        sentiment_counts = {
            'Positive': sum(1 for t in st.session_state.tweets if t.get('sentiment') == 'positive'),
            'Negative': sum(1 for t in st.session_state.tweets if t.get('sentiment') == 'negative'),
            'Neutral': sum(1 for t in st.session_state.tweets if t.get('sentiment') == 'neutral')
        }
        
        fig = px.pie(
            values=list(sentiment_counts.values()),
            names=list(sentiment_counts.keys()),
            color_discrete_map={
                'Positive': '#00ff88',
                'Negative': '#ff4444',
                'Neutral': '#ffaa00'
            },
            hole=0.4
        )
        
        fig.update_traces(
            textposition='inside',
            textinfo='percent+label',
            marker=dict(
                line=dict(color='#ffffff', width=2),
                colors=['#00ff88', '#ff4444', '#ffaa00']
            ),
            textfont=dict(color='#ffffff', family='Inter', size=12)
        )
        
        fig.update_layout(
            paper_bgcolor='#0f0f0f',
            plot_bgcolor='#0f0f0f',
            font_color='#ffffff',
            font_family='Inter',
            legend=dict(
                bgcolor='#0f0f0f',
                bordercolor='#ff0000',
                font=dict(size=12, family='Inter', color='#ffffff')
            ),
            title_font=dict(size=16, family='Inter', color='#ffffff'),
            margin=dict(t=20, b=20, l=20, r=20)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("Sentiment Timeline")
        
        df = pd.DataFrame(st.session_state.tweets)
        df['timestamp'] = pd.to_datetime(df['created_at'])
        df['time'] = df['timestamp'].dt.strftime('%H:%M:%S')
        
        fig = go.Figure()
        
        colors = {
            'positive': '#00ff88',
            'negative': '#ff4444',
            'neutral': '#ffaa00'
        }
        
        for sentiment in ['positive', 'negative', 'neutral']:
            sentiment_data = df[df['sentiment'] == sentiment]
            if not sentiment_data.empty:
                fig.add_trace(go.Scatter(
                    x=sentiment_data['time'],
                    y=sentiment_data['compound'],
                    mode='markers+lines',
                    name=sentiment.capitalize(),
                    line=dict(color=colors[sentiment], width=3),
                    marker=dict(
                        color=colors[sentiment],
                        size=8,
                        line=dict(color='#ffffff', width=2)
                    )
                ))
        
        fig.update_layout(
            title="Sentiment Score Over Time",
            xaxis_title="Time",
            yaxis_title="Sentiment Score",
            paper_bgcolor='#0f0f0f',
            plot_bgcolor='#0f0f0f',
            font_color='#ffffff',
            font_family='Inter',
            legend=dict(
                bgcolor='#0f0f0f',
                bordercolor='#ff0000',
                font=dict(size=12, family='Inter', color='#ffffff')
            ),
            title_font=dict(size=16, family='Inter', color='#ffffff'),
            hovermode='x unified',
            margin=dict(t=20, b=20, l=20, r=20)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")

# Live Tweet Stream
st.subheader("Live Tweet Stream")

if st.session_state.tweets:
    recent_tweets = st.session_state.tweets[-15:]  # Last 15 tweets
    
    for tweet in reversed(recent_tweets):
        sentiment = tweet.get('sentiment', 'neutral')
        confidence = tweet.get('confidence', 0)
        author = tweet.get('author', 'unknown')
        text = tweet.get('text', 'N/A')
        
        tweet_class = f"tweet-card tweet-{sentiment}"
        sentiment_emoji = {"positive": "😊", "negative": "😞", "neutral": "😐"}[sentiment]
        
        st.markdown(f"""
        <div class="{tweet_class}">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                <strong style="font-size: 1.1em; font-weight: 700; color: #ffffff;">
                    {sentiment_emoji} {sentiment.upper()}
                </strong>
                <span style="color: #cccccc; font-size: 0.9em;">
                    {confidence:.2f} confidence
                </span>
            </div>
            <div style="color: #ffffff; font-size: 0.9em; margin-bottom: 8px; font-weight: 600;">
                @{author}
            </div>
            <div style="font-size: 1.0em; line-height: 1.4; margin-bottom: 8px; color: #ffffff;">
                {text}
            </div>
            <div style="color: #cccccc; font-size: 0.8em; border-top: 1px solid #1a1a1a; padding-top: 8px;">
                P:{tweet.get('positive_score', 0):.2f} | N:{tweet.get('negative_score', 0):.2f} | Neu:{tweet.get('neutral_score', 0):.2f}
            </div>
        </div>
        """, unsafe_allow_html=True)

else:
    # Simple message when no tweets
    st.markdown('<div style="text-align: center; padding: 40px; color: #ffffff; font-size: 1.2em;">📭 No tweets yet! Use manual generation or start auto generation.</div>', unsafe_allow_html=True)

# Auto-refresh
if st.session_state.streaming_active:
    time.sleep(2)
    st.rerun()
