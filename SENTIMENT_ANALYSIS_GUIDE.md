# News Sentiment Analysis Guide

## Overview

The Stock Analyzer now includes advanced news sentiment analysis that incorporates recent market news into stock forecasts. This feature analyzes news articles from the last 5 business days to provide sentiment-based insights.

## Features

### 1. **News Data Collection**
- Fetches recent news articles using Alpha Vantage News Sentiment API
- Analyzes articles from the last 5 business days
- Filters and prioritizes relevant news for the selected stock

### 2. **Basic Sentiment Analysis**
- Overall sentiment classification (Bullish/Bearish/Neutral)
- Sentiment score (-1.0 to +1.0)
- Article distribution (Positive/Negative/Neutral counts)
- Confidence level based on article volume

### 3. **AI-Powered Sentiment Analysis**
- Claude AI analyzes news themes and market impact
- Identifies key themes and topics
- Assesses potential price impact
- Provides short-term outlook based on news

### 4. **Integration with Forecasting**
- Sentiment data is incorporated into AI forecasts
- Claude considers both technical indicators and news sentiment
- Enhanced forecast accuracy with real-world context

## How It Works

### Data Flow

```
1. Fetch News Articles (Alpha Vantage API)
   ↓
2. Basic Sentiment Analysis (Built-in scores)
   ↓
3. AI Sentiment Analysis (Claude AI)
   ↓
4. Integration with Technical Analysis
   ↓
5. Enhanced Forecast Generation
```

### Sentiment Scoring

**Sentiment Score Range:**
- **+0.15 to +1.0**: Bullish (Positive sentiment)
- **-0.15 to +0.15**: Neutral (Mixed sentiment)
- **-1.0 to -0.15**: Bearish (Negative sentiment)

**Confidence Levels:**
- **High**: 10+ articles analyzed
- **Medium**: 5-9 articles analyzed
- **Low**: <5 articles analyzed

## Using Sentiment Analysis

### In the Application

1. **Fetch Stock Data** (Option 1)
   ```
   Enter stock ticker symbol: AAPL
   Select duration: [1] Last 100 days
   ```

2. **Generate Forecast** (Option 7)
   ```
   Select forecast period: [1] 1 month
   Include news sentiment analysis? (y/n): y
   ```

3. **View Results**
   - The forecast summary will include a "NEWS SENTIMENT ANALYSIS" section
   - Shows article count, sentiment score, and AI insights
   - Sentiment is factored into the AI forecast

### Programmatic Usage

```python
from news_sentiment_analyzer import NewsSentimentAnalyzer

# Initialize
analyzer = NewsSentimentAnalyzer(
    alpha_vantage_key="your-key",
    anthropic_api_key="your-key"
)

# Get comprehensive sentiment
sentiment = analyzer.get_comprehensive_sentiment("AAPL", days=5)

# Access results
print(f"Articles: {sentiment['articles_analyzed']}")
print(f"Sentiment: {sentiment['basic_sentiment']['overall_sentiment']}")
print(f"Score: {sentiment['basic_sentiment']['sentiment_score']}")
print(f"AI Analysis: {sentiment['ai_sentiment']}")
```

## API Requirements

### Alpha Vantage API
- **Endpoint**: NEWS_SENTIMENT
- **Rate Limit**: 25 requests/day (free tier)
- **Data**: News articles with sentiment scores

### Anthropic API
- **Model**: Claude 3 Sonnet
- **Purpose**: Advanced sentiment analysis and theme extraction
- **Cost**: ~$0.003 per analysis

## Sentiment Analysis Output

### Basic Sentiment
```json
{
  "overall_sentiment": "bullish",
  "sentiment_score": 0.273,
  "positive_count": 12,
  "negative_count": 3,
  "neutral_count": 5,
  "article_count": 20,
  "confidence": "high"
}
```

### AI Sentiment
```json
{
  "sentiment": "bullish",
  "price_impact": "positive",
  "impact_magnitude": "medium",
  "key_themes": [
    "Strong earnings report",
    "Product innovation",
    "Market expansion"
  ],
  "confidence": "high",
  "reasoning": "Recent news shows...",
  "outlook": "Positive momentum expected..."
}
```

## Best Practices

### 1. **Timing**
- Run sentiment analysis during market hours for most recent news
- News is most relevant for short-term forecasts (1-3 months)
- Weekend analysis may have limited recent articles

### 2. **Interpretation**
- Combine sentiment with technical indicators
- High confidence sentiment (10+ articles) is more reliable
- Consider sentiment magnitude, not just direction

### 3. **Limitations**
- News sentiment is backward-looking (past 5 days)
- Market may have already priced in the news
- Unexpected events can override sentiment trends

### 4. **API Usage**
- Be mindful of API rate limits
- Cache results when possible
- Use sentiment analysis selectively for important forecasts

## Example Output

```
============================================================
  NEWS SENTIMENT ANALYSIS (Last 5 Business Days)
============================================================
  Articles Analyzed: 18
  Overall Sentiment: BULLISH
  Sentiment Score:   0.245
  Distribution:      11 Positive, 3 Negative, 4 Neutral

  AI Sentiment:      BULLISH
  Price Impact:      POSITIVE
  Impact Magnitude:  MEDIUM
  Key Themes:        Strong earnings, Product launch, Market share gains
```

## Troubleshooting

### No Articles Found
- **Cause**: Stock may not have recent news coverage
- **Solution**: Try a more popular stock or check ticker symbol

### API Rate Limit
- **Cause**: Exceeded 25 requests/day (free tier)
- **Solution**: Wait 24 hours or upgrade to premium

### Sentiment Analysis Disabled
- **Cause**: Missing API keys
- **Solution**: Set ANTHROPIC_API_KEY environment variable

### Low Confidence Results
- **Cause**: Few articles available (<5)
- **Solution**: Results may be less reliable; use with caution

## Advanced Features

### Custom Sentiment Weights
You can adjust how sentiment influences forecasts by modifying the prompt in `stock_forecaster.py`:

```python
# Emphasize sentiment more
prompt += "\nGive extra weight to recent news sentiment in your analysis."

# Or less
prompt += "\nConsider news sentiment as a secondary factor."
```

### Historical Sentiment Tracking
Track sentiment over time to identify trends:

```python
# Collect sentiment daily
sentiments = []
for day in range(30):
    sentiment = analyzer.get_comprehensive_sentiment(symbol, days=1)
    sentiments.append(sentiment)

# Analyze trend
# (Implementation left as exercise)
```

## Related Documentation

- [API Setup Guide](API_SETUP.md) - Configure API keys
- [Forecasting Guide](FORECASTING_GUIDE.md) - General forecasting information
- [Usage Examples](USAGE_EXAMPLES.md) - Complete usage examples

## Support

For issues or questions:
1. Check API key configuration
2. Verify API rate limits
3. Review error messages in console
4. Consult Alpha Vantage and Anthropic documentation

---

**Note**: News sentiment analysis is a powerful tool but should be used as part of a comprehensive analysis strategy. Always combine with technical analysis, fundamental analysis, and your own research.