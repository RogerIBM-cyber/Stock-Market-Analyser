"""
News Sentiment Analyzer Module
Fetches and analyzes news sentiment for stock forecasting
"""

import requests
import pandas as pd
from datetime import datetime, timedelta
from typing import Optional, Dict, List, Tuple
import anthropic
import warnings
warnings.filterwarnings('ignore')


class NewsSentimentAnalyzer:
    """Analyze news sentiment for stock forecasting"""
    
    def __init__(self, alpha_vantage_key: str, anthropic_api_key: Optional[str] = None):
        """
        Initialize the News Sentiment Analyzer
        
        Args:
            alpha_vantage_key: Alpha Vantage API key for news data
            anthropic_api_key: Anthropic API key for Claude sentiment analysis
        """
        self.alpha_vantage_key = alpha_vantage_key
        self.client = anthropic.Anthropic(api_key=anthropic_api_key) if anthropic_api_key else None
        self.base_url = "https://www.alphavantage.co/query"
    
    def fetch_news(self, symbol: str, days: int = 5) -> List[Dict]:
        """
        Fetch recent news articles for a stock symbol
        
        Args:
            symbol: Stock ticker symbol
            days: Number of days to look back (default: 5 business days)
            
        Returns:
            List of news articles with metadata
        """
        try:
            # Calculate time range
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days * 2)  # Extra buffer for weekends
            
            # Alpha Vantage News Sentiment API
            params = {
                "function": "NEWS_SENTIMENT",
                "tickers": symbol,
                "time_from": start_date.strftime("%Y%m%dT0000"),
                "time_to": end_date.strftime("%Y%m%dT2359"),
                "limit": 50,
                "apikey": self.alpha_vantage_key
            }
            
            response = requests.get(self.base_url, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            # Check for errors
            if "Error Message" in data:
                print(f"API Error: {data['Error Message']}")
                return []
            
            if "Note" in data:
                print(f"API Limit: {data['Note']}")
                return []
            
            if "Information" in data:
                print(f"API Info: {data['Information']}")
                return []
            
            # Extract news feed
            if "feed" not in data:
                print("No news data found in response")
                return []
            
            news_articles = data["feed"]
            
            # Filter to last N business days
            filtered_articles = []
            business_days_count = 0
            current_date = end_date.date()
            
            for article in news_articles:
                try:
                    article_date = datetime.strptime(
                        article.get("time_published", "")[:8], 
                        "%Y%m%d"
                    ).date()
                    
                    # Count business days
                    if article_date.weekday() < 5:  # Monday = 0, Friday = 4
                        if article_date != current_date:
                            business_days_count += 1
                            current_date = article_date
                        
                        if business_days_count <= days:
                            filtered_articles.append(article)
                except Exception as e:
                    continue
            
            return filtered_articles[:20]  # Limit to 20 most recent
            
        except requests.exceptions.RequestException as e:
            print(f"Network error fetching news: {e}")
            return []
        except Exception as e:
            print(f"Error fetching news: {e}")
            return []
    
    def analyze_sentiment_basic(self, articles: List[Dict]) -> Dict:
        """
        Basic sentiment analysis using Alpha Vantage's built-in scores
        
        Args:
            articles: List of news articles
            
        Returns:
            Dictionary with sentiment statistics
        """
        if not articles:
            return {
                "overall_sentiment": "neutral",
                "sentiment_score": 0.0,
                "positive_count": 0,
                "negative_count": 0,
                "neutral_count": 0,
                "article_count": 0,
                "confidence": "low"
            }
        
        sentiments = []
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        
        for article in articles:
            # Get ticker-specific sentiment if available
            ticker_sentiment = None
            if "ticker_sentiment" in article:
                for ts in article["ticker_sentiment"]:
                    if ts.get("ticker"):
                        try:
                            score = float(ts.get("ticker_sentiment_score", 0))
                            sentiments.append(score)
                            ticker_sentiment = ts.get("ticker_sentiment_label", "Neutral")
                            break
                        except (ValueError, TypeError):
                            continue
            
            # Fallback to overall sentiment
            if ticker_sentiment is None and "overall_sentiment_score" in article:
                try:
                    score = float(article["overall_sentiment_score"])
                    sentiments.append(score)
                    ticker_sentiment = article.get("overall_sentiment_label", "Neutral")
                except (ValueError, TypeError):
                    continue
            
            # Count sentiment types
            if ticker_sentiment:
                if "Bullish" in ticker_sentiment or "Positive" in ticker_sentiment:
                    positive_count += 1
                elif "Bearish" in ticker_sentiment or "Negative" in ticker_sentiment:
                    negative_count += 1
                else:
                    neutral_count += 1
        
        # Calculate overall sentiment
        if sentiments:
            avg_sentiment = sum(sentiments) / len(sentiments)
            
            if avg_sentiment > 0.15:
                overall = "bullish"
            elif avg_sentiment < -0.15:
                overall = "bearish"
            else:
                overall = "neutral"
            
            # Confidence based on article count and consistency
            confidence = "high" if len(articles) >= 10 else "medium" if len(articles) >= 5 else "low"
        else:
            avg_sentiment = 0.0
            overall = "neutral"
            confidence = "low"
        
        return {
            "overall_sentiment": overall,
            "sentiment_score": avg_sentiment,
            "positive_count": positive_count,
            "negative_count": negative_count,
            "neutral_count": neutral_count,
            "article_count": len(articles),
            "confidence": confidence
        }
    
    def analyze_sentiment_ai(self, symbol: str, articles: List[Dict]) -> Dict:
        """
        Advanced sentiment analysis using Claude AI
        
        Args:
            symbol: Stock ticker symbol
            articles: List of news articles
            
        Returns:
            Dictionary with AI-powered sentiment analysis
        """
        if not self.client:
            return {
                "sentiment": "neutral",
                "impact": "low",
                "key_themes": ["AI analysis not available"],
                "price_impact": "neutral",
                "reasoning": "Claude AI not configured"
            }
        
        if not articles:
            return {
                "sentiment": "neutral",
                "impact": "low",
                "key_themes": ["No recent news"],
                "price_impact": "neutral",
                "reasoning": "No news articles found for analysis"
            }
        
        try:
            # Prepare news summary for Claude
            news_summary = []
            for i, article in enumerate(articles[:15], 1):  # Limit to 15 articles
                title = article.get("title", "No title")
                summary = article.get("summary", "")[:200]  # Limit summary length
                source = article.get("source", "Unknown")
                time_pub = article.get("time_published", "")
                
                news_summary.append(f"{i}. [{source}] {title}\n   {summary}\n   Published: {time_pub[:8]}")
            
            news_text = "\n\n".join(news_summary)
            
            prompt = f"""You are a financial analyst specializing in sentiment analysis and market impact assessment. Analyze the following recent news articles about {symbol} and provide a comprehensive sentiment analysis.

Recent News Articles (Last 5 Business Days):
{news_text}

Please analyze:
1. Overall market sentiment (bullish/bearish/neutral)
2. Potential price impact (positive/negative/neutral)
3. Impact magnitude (high/medium/low)
4. Key themes and topics in the news
5. Short-term outlook based on news sentiment

Format your response as JSON with these exact keys:
- sentiment: "bullish" | "bearish" | "neutral"
- price_impact: "positive" | "negative" | "neutral"
- impact_magnitude: "high" | "medium" | "low"
- key_themes: [array of 3-5 key themes]
- confidence: "high" | "medium" | "low"
- reasoning: detailed explanation (2-3 sentences)
- outlook: short-term outlook (1-2 sentences)"""

            # Call Claude API
            # Try multiple model versions for compatibility
            models_to_try = [
                "claude-3-5-sonnet-20241022",
                "claude-3-5-sonnet-20240620",
                "claude-3-opus-20240229",
                "claude-3-sonnet-20240229",
                "claude-3-haiku-20240307"
            ]
            
            message = None
            last_error = None
            
            for model in models_to_try:
                try:
                    message = self.client.messages.create(
                        model=model,
                        max_tokens=1500,
                        temperature=0.3,
                        messages=[
                            {"role": "user", "content": prompt}
                        ]
                    )
                    break  # Success!
                except Exception as e:
                    last_error = e
                    continue
            
            if message is None:
                # All models failed
                raise Exception(f"No Claude models available. Last error: {last_error}")
            
            # Parse response
            response_text = ""
            for block in message.content:
                if block.type == 'text':
                    response_text += block.text
            
            # Extract JSON
            import json
            import re
            
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                analysis = json.loads(json_match.group())
            else:
                # Fallback
                analysis = {
                    "sentiment": "neutral",
                    "price_impact": "neutral",
                    "impact_magnitude": "medium",
                    "key_themes": ["Analysis in progress"],
                    "confidence": "medium",
                    "reasoning": response_text[:200],
                    "outlook": "Mixed signals from recent news"
                }
            
            return analysis
            
        except Exception as e:
            print(f"AI sentiment analysis error: {e}")
            return {
                "sentiment": "neutral",
                "price_impact": "neutral",
                "impact_magnitude": "low",
                "key_themes": ["Error in analysis"],
                "confidence": "low",
                "reasoning": f"Error: {str(e)}",
                "outlook": "Unable to analyze sentiment"
            }
    
    def get_comprehensive_sentiment(self, symbol: str, days: int = 5) -> Dict:
        """
        Get comprehensive sentiment analysis combining basic and AI methods
        
        Args:
            symbol: Stock ticker symbol
            days: Number of business days to analyze
            
        Returns:
            Dictionary with complete sentiment analysis
        """
        print(f"\n📰 Fetching news for {symbol} (last {days} business days)...")
        articles = self.fetch_news(symbol, days)
        
        if not articles:
            print("⚠️  No news articles found")
            return {
                "symbol": symbol,
                "articles_analyzed": 0,
                "basic_sentiment": self.analyze_sentiment_basic([]),
                "ai_sentiment": self.analyze_sentiment_ai(symbol, []),
                "articles": []
            }
        
        print(f"✓ Found {len(articles)} relevant articles")
        
        print("📊 Analyzing sentiment (basic metrics)...")
        basic_sentiment = self.analyze_sentiment_basic(articles)
        
        print("🤖 Analyzing sentiment (AI-powered)...")
        ai_sentiment = self.analyze_sentiment_ai(symbol, articles)
        
        return {
            "symbol": symbol,
            "articles_analyzed": len(articles),
            "basic_sentiment": basic_sentiment,
            "ai_sentiment": ai_sentiment,
            "articles": articles[:10]  # Include top 10 articles
        }


# Made with Bob