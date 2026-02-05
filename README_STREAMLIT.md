# 🐦 Twitter Sentiment Analysis Dashboard - Streamlit Version

A modern, error-free real-time Twitter sentiment analysis dashboard built with Streamlit, featuring a stunning red theme and high-quality visualizations.

## ✨ Features

### 🎨 Modern UI Design
- **Red Theme**: Beautiful gradient-based red color scheme
- **Modern Fonts**: Inter font family for professional appearance
- **Responsive Design**: Works perfectly on all screen sizes
- **Interactive Elements**: Hover effects, animations, and transitions
- **High-Quality Visualizations**: Professional charts with Plotly

### 📊 Real-Time Analytics
- **Live Sentiment Analysis**: VADER + TextBlob combined analysis
- **Interactive Charts**: Pie charts, timelines, histograms
- **Trending Hashtags**: Real-time hashtag tracking
- **Tweet Cards**: Beautiful tweet display with sentiment badges
- **Auto-Refresh**: Automatic updates when streaming

### 🚀 Easy to Use
- **One-Click Start**: Simple batch file launcher
- **Error-Free**: Robust error handling and dependency management
- **No Complex Setup**: Everything works out of the box
- **User-Friendly**: Intuitive controls and clear interface

## 🚀 Quick Start

### Option 1: One-Click Launch (Recommended)
1. Double-click `START_DASHBOARD.bat`
2. Wait for dependencies to install
3. Dashboard opens automatically at http://localhost:8501

### Option 2: Manual Launch
```bash
# Install dependencies
pip install streamlit plotly pandas numpy tweepy vaderSentiment nltk textblob

# Run dashboard
streamlit run simple_streamlit_dashboard.py
```

### Option 3: Python Launcher
```bash
python run_streamlit.py
```

## 🌐 Dashboard Features

### Control Panel (Sidebar)
- **Streaming Status**: Live status indicator with animations
- **Hashtag Input**: Track custom hashtags in real-time
- **Streaming Controls**: Start/stop streaming with one click
- **Quick Stats**: Overview of sentiment counts
- **Clear Data**: Reset all data and statistics

### Main Dashboard
- **Metrics Cards**: Beautiful gradient cards showing:
  - Total tweets processed
  - Positive, negative, neutral counts
  - Hover animations and effects

### High-Quality Visualizations
- **Sentiment Distribution**: Interactive pie chart with hover details
- **Sentiment Timeline**: Real-time sentiment score progression
- **Score Histogram**: Distribution of sentiment scores
- **Trending Hashtags**: Popular hashtags with pill-style display

### Recent Tweets Section
- **Tweet Cards**: Modern card design for each tweet
- **Sentiment Badges**: Color-coded sentiment indicators
- **Hashtag Pills**: Clickable hashtag displays
- **Score Display**: Precise sentiment scores
- **Time Stamps**: Real-time tweet timing

## 🎨 Design Features

### Red Theme
- **Primary Colors**: #dc2626, #ef4444, #f87171
- **Background**: Dark theme (#0a0a0a, #1a1a1a)
- **Accent Colors**: Green for positive, yellow for neutral
- **Gradients**: Beautiful gradient effects throughout

### Modern Elements
- **Inter Font**: Professional, readable typography
- **Smooth Animations**: Hover effects and transitions
- **Card Designs**: Elevated cards with shadows
- **Status Indicators**: Pulsing status lights
- **Responsive Layout**: Adapts to screen size

### Interactive Features
- **Hover Effects**: All interactive elements respond to hover
- **Smooth Transitions**: CSS transitions for better UX
- **Click Actions**: Functional buttons and controls
- **Auto-Refresh**: Live data updates when streaming

## 🔧 Technical Features

### Error Handling
- **Graceful Failures**: No crashes, proper error messages
- **Dependency Management**: Automatic dependency installation
- **Unicode Support**: Handles all tweet content properly
- **Connection Recovery**: Robust Twitter API handling

### Performance
- **Optimized Rendering**: Efficient chart updates
- **Memory Management**: Proper data cleanup
- **Fast Loading**: Quick startup times
- **Smooth Updates**: No lag during real-time updates

### Data Processing
- **Advanced Preprocessing**: URL removal, mention filtering
- **Sentiment Analysis**: Combined VADER + TextBlob
- **Spam Filtering**: Automatic retweet and spam removal
- **Language Detection**: English tweets only

## 📱 Access Information

### Dashboard URL
```
http://localhost:8501
```

### Port Configuration
- **Default Port**: 8501
- **Alternative Port**: Edit `START_DASHBOARD.bat` to change
- **Network Access**: Available on all network interfaces

## 🛠️ Troubleshooting

### Common Issues

1. **Port Already in Use**:
   - Close other applications using port 8501
   - Or edit the batch file to use a different port

2. **Dependencies Missing**:
   - Run `START_DASHBOARD.bat` (it auto-installs dependencies)
   - Or manually install: `pip install streamlit plotly pandas numpy tweepy vaderSentiment nltk textblob`

3. **Twitter API Issues**:
   - Check API keys in `config.py`
   - Verify Twitter API permissions
   - Check internet connection

4. **Dashboard Not Loading**:
   - Wait for dependency installation to complete
   - Refresh the browser page
   - Check console for error messages

### Getting Help

1. **Check Logs**: Look at console output for error messages
2. **Verify Dependencies**: Ensure all packages are installed
3. **Test Connection**: Check internet and Twitter API access
4. **Restart**: Close and restart the dashboard

## 📁 File Structure

```
twitter-sentiment-analysis/
├── simple_streamlit_dashboard.py    # Main Streamlit dashboard
├── run_streamlit.py               # Python launcher script
├── START_DASHBOARD.bat            # One-click batch launcher
├── config.py                     # Configuration with API keys
├── requirements.txt               # Python dependencies
├── data_preprocessor.py          # Text preprocessing
├── sentiment_analyzer.py         # Sentiment analysis
├── twitter_streamer.py           # Twitter API integration
├── data_storage.py              # Data storage system
└── README_STREAMLIT.md          # This file
```

## 🎯 Usage Tips

### Best Practices
1. **Start Streaming**: Click "Start" button to begin data collection
2. **Monitor Hashtags**: Track relevant hashtags for your interests
3. **Watch Trends**: Observe sentiment changes over time
4. **Export Data**: Use the clear function to reset and start fresh

### Hashtag Tips
- Use popular, active hashtags for more data
- Combine general and specific hashtags
- Avoid overly restrictive hashtags
- Update hashtags based on current events

### Dashboard Tips
- Let it run for a few minutes to collect data
- Watch the timeline for sentiment trends
- Check trending hashtags for popular topics
- Use the clear button to reset statistics

## 🚀 Advanced Usage

### Custom Configuration
Edit `config.py` to customize:
- Twitter API credentials
- Default hashtags
- Sentiment thresholds
- Storage settings

### Data Export
The dashboard automatically saves data to SQLite database
- Location: `tweets.db` in project directory
- Format: Structured tweet data with sentiment analysis
- Retention: Automatic cleanup of old data

## 📞 Support

### Quick Solutions
- **Restart**: Close and reopen the dashboard
- **Clear Data**: Use the clear button to reset
- **Check Dependencies**: Run the batch file to verify
- **Update Packages**: Update to latest versions

### Error Messages
- **"Port in use"**: Change port or close other apps
- **"Module not found"**: Run dependency installation
- **"API error"**: Check Twitter API keys and permissions

---

## 🎉 Enjoy Your Dashboard!

You now have a professional, modern Twitter sentiment analysis dashboard with:
- ✅ Beautiful red theme design
- ✅ High-quality visualizations
- ✅ Error-free operation
- ✅ Easy one-click launch
- ✅ Real-time sentiment analysis
- ✅ Modern UI/UX

**Dashboard Link**: http://localhost:8501

Built with ❤️ using Streamlit, Plotly, and modern web technologies.
