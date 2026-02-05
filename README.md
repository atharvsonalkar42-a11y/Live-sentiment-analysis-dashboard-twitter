# 🐦 Twitter Sentiment Analysis Dashboard

A real-time Twitter sentiment analysis system that tracks hashtags, processes tweets, and provides live sentiment visualization using modern web technologies.

## ✨ Features

### 🚀 Real-Time Processing
- **Live Twitter Streaming**: Real-time tweet collection using Twitter API v2
- **Advanced Preprocessing**: URL removal, mention filtering, lowercase conversion, special character removal, stopword elimination
- **Sentiment Analysis**: Combined VADER + TextBlob analysis for accurate sentiment detection
- **Spam Filtering**: Automatic filtering of retweets and spam content

### 📊 Interactive Dashboard
- **Modern UI**: Built with Dash and Bootstrap components
- **Real-Time Charts**: Live updating sentiment distribution, timeline, and histograms
- **Trending Hashtags**: Track most popular hashtags in real-time
- **Tweet Table**: View recent tweets with sentiment scores
- **Control Panel**: Start/stop streaming, update hashtags, clear data

### 💾 Flexible Storage
- **Multiple Backends**: Memory, SQLite, or Redis storage options
- **Automatic Cleanup**: Configurable data retention and cleanup
- **Export Functionality**: Export data to CSV for further analysis

### 🎯 Smart Filtering
- **Language Filtering**: English tweets only
- **Hashtag Tracking**: Customizable hashtag-based monitoring
- **Quality Control**: Remove low-quality and spam content

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- Twitter Developer Account with API access

### Setup Steps

1. **Clone or Download** the project files to your desired directory

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Twitter API**:
   - The API keys are already configured in `config.py`
   - Ensure you have the necessary Twitter API permissions

4. **Run the Application**:
   ```bash
   python main.py
   ```

## 🚀 Quick Start

### Basic Usage
```bash
# Run with default settings
python main.py

# Run on custom port
python main.py --port 8080

# Track specific hashtags
python main.py --hashtags "python,ai,machinelearning"

# Use memory storage for testing
python main.py --storage-type memory

# Debug mode without streaming
python main.py --debug --no-stream
```

### Dashboard Access
Once running, open your browser and navigate to:
```
http://localhost:8050
```

## 📖 Usage Guide

### Dashboard Controls

1. **Control Panel**:
   - **Track Hashtags**: Enter comma-separated hashtags to monitor
   - **Start/Stop Streaming**: Control real-time data collection
   - **Clear Data**: Reset all stored data and statistics

2. **Statistics Cards**:
   - Total tweets processed
   - Positive, negative, and neutral tweet counts

3. **Visualizations**:
   - **Sentiment Distribution**: Pie chart showing sentiment breakdown
   - **Sentiment Timeline**: Real-time sentiment score progression
   - **Score Distribution**: Histogram of sentiment scores
   - **Trending Hashtags**: Most popular hashtags

4. **Recent Tweets Table**:
   - Latest tweets with sentiment analysis
   - Real-time updates as new tweets arrive

### Configuration Options

Edit `config.py` to customize:
- Twitter API credentials
- Default hashtags to track
- Sentiment thresholds
- Storage settings
- Dashboard update intervals

## 🏗️ Architecture

### System Components

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Twitter API   │───▶│  TwitterStreamer │───▶│ DataPreprocessor│
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                                        │
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Dashboard     │◀───│  TweetStorage    │◀───│SentimentAnalyzer│
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

### Data Flow

1. **TwitterStreamer**: Collects real-time tweets using Twitter API
2. **DataPreprocessor**: Cleans and filters tweet content
3. **SentimentAnalyzer**: Analyzes sentiment using VADER + TextBlob
4. **TweetStorage**: Temporarily stores processed tweets
5. **Dashboard**: Visualizes data with real-time updates

## 📁 Project Structure

```
twitter-sentiment-analysis/
├── main.py                 # Main application entry point
├── config.py              # Configuration settings
├── requirements.txt        # Python dependencies
├── dashboard.py           # Dashboard application
├── twitter_streamer.py    # Twitter API integration
├── data_preprocessor.py   # Text preprocessing pipeline
├── sentiment_analyzer.py  # Sentiment analysis engine
├── data_storage.py        # Data storage management
├── README.md             # This file
└── logs/                 # Application logs (created automatically)
```

## 🔧 Advanced Configuration

### Storage Backends

**Memory Storage** (Fastest, data lost on restart):
```bash
python main.py --storage-type memory
```

**SQLite Storage** (Persistent, default):
```bash
python main.py --storage-type sqlite
```

**Redis Storage** (Fast, requires Redis server):
```bash
python main.py --storage-type redis
```

### Custom Hashtags

Track specific topics:
```bash
python main.py --hashtags "cryptocurrency,bitcoin,ethereum"
```

### Debug Mode

Enable detailed logging:
```bash
python main.py --debug --log-level DEBUG
```

## 📊 API Reference

### TwitterStreamer Class

```python
streamer = TwitterStreamer()
streamer.start_streaming(["python", "ai"])
streamer.stop_streaming()
stats = streamer.get_statistics()
```

### SentimentAnalyzer Class

```python
analyzer = SentimentAnalyzer()
result = analyzer.analyze_tweet("I love Python!")
print(result["sentiment"])  # positive, negative, neutral
```

### TweetStorage Class

```python
storage = TweetStorage("sqlite")
storage.store_tweet(tweet_data)
recent = storage.get_recent_tweets(limit=100)
stats = storage.get_sentiment_statistics(hours=1)
```

## 🚨 Troubleshooting

### Common Issues

1. **Twitter API Errors**:
   - Verify API keys in `config.py`
   - Check Twitter API rate limits
   - Ensure proper API permissions

2. **Import Errors**:
   - Install all dependencies: `pip install -r requirements.txt`
   - Check Python version (3.8+ required)

3. **Dashboard Not Loading**:
   - Check if port is available
   - Try different port: `python main.py --port 8081`
   - Check firewall settings

4. **No Tweets Received**:
   - Verify hashtag spelling
   - Check if hashtags are currently trending
   - Ensure English language filter is appropriate

### Debug Mode

Enable debug logging for detailed error information:
```bash
python main.py --debug --log-level DEBUG
```

Check the log file for detailed error messages:
```
tail -f sentiment_analysis.log
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Twitter API** for providing access to real-time tweet data
- **VADER Sentiment** for excellent social media sentiment analysis
- **TextBlob** for additional NLP capabilities
- **Plotly Dash** for the interactive dashboard framework
- **Bootstrap** for the modern UI components

## 📞 Support

For issues and questions:
1. Check the troubleshooting section above
2. Review the log files for error details
3. Create an issue with detailed information about the problem

---

**Built with ❤️ for real-time social media sentiment analysis**
