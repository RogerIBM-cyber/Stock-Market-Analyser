"""
Stock Forecasting Module
Advanced stock price forecasting using Claude AI and statistical methods
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Optional, Dict, List, Tuple
import anthropic
from sklearn.preprocessing import MinMaxScaler
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.tsa.arima.model import ARIMA
from news_sentiment_analyzer import NewsSentimentAnalyzer
import warnings
warnings.filterwarnings('ignore')


class StockForecaster:
    """Advanced stock price forecasting using multiple methods"""
    
    def __init__(self, anthropic_api_key: Optional[str] = None, alpha_vantage_key: Optional[str] = None):
        """
        Initialize the Stock Forecaster
        
        Args:
            anthropic_api_key: Anthropic API key for Claude (optional)
            alpha_vantage_key: Alpha Vantage API key for news data (optional)
        """
        self.client = anthropic.Anthropic(api_key=anthropic_api_key) if anthropic_api_key else None
        self.scaler = MinMaxScaler()
        self.sentiment_analyzer = NewsSentimentAnalyzer(
            alpha_vantage_key, anthropic_api_key
        ) if alpha_vantage_key and anthropic_api_key else None
    
    def prepare_data(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict]:
        """
        Prepare and analyze historical data
        
        Args:
            df: DataFrame with stock data
            
        Returns:
            Tuple of (prepared_df, statistics_dict)
        """
        # Calculate technical indicators
        df = df.copy()
        
        # Moving averages
        df['MA_7'] = df['close'].rolling(window=7).mean()
        df['MA_21'] = df['close'].rolling(window=21).mean()
        df['MA_50'] = df['close'].rolling(window=50).mean()
        
        # Volatility
        df['returns'] = df['close'].pct_change()
        df['volatility'] = df['returns'].rolling(window=21).std()
        
        # RSI (Relative Strength Index)
        delta = df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        # MACD
        exp1 = df['close'].ewm(span=12, adjust=False).mean()
        exp2 = df['close'].ewm(span=26, adjust=False).mean()
        df['MACD'] = exp1 - exp2
        df['MACD_signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
        
        # Calculate statistics
        stats = {
            'current_price': df['close'].iloc[-1],
            'avg_price': df['close'].mean(),
            'volatility': df['volatility'].iloc[-1] if not pd.isna(df['volatility'].iloc[-1]) else 0,
            'trend': 'bullish' if df['close'].iloc[-1] > df['MA_50'].iloc[-1] else 'bearish',
            'rsi': df['RSI'].iloc[-1] if not pd.isna(df['RSI'].iloc[-1]) else 50,
            'volume_trend': df['volume'].tail(10).mean() / df['volume'].mean(),
            'price_change_30d': ((df['close'].iloc[-1] - df['close'].iloc[-30]) / df['close'].iloc[-30] * 100) if len(df) >= 30 else 0
        }
        
        return df, stats
    
    def arima_forecast(self, df: pd.DataFrame, periods: int) -> pd.Series:
        """
        ARIMA forecasting method
        
        Args:
            df: DataFrame with stock data
            periods: Number of periods to forecast
            
        Returns:
            Series with forecasted values
        """
        try:
            # Use closing prices
            prices = df['close'].values
            
            # Fit ARIMA model (auto-selected parameters)
            model = ARIMA(prices, order=(5, 1, 2))
            fitted_model = model.fit()
            
            # Forecast
            forecast = fitted_model.forecast(steps=periods)
            
            return pd.Series(forecast)
        except Exception as e:
            print(f"ARIMA forecast error: {e}")
            return pd.Series(dtype=float)
    
    def exponential_smoothing_forecast(self, df: pd.DataFrame, periods: int) -> pd.Series:
        """
        Exponential Smoothing (Holt-Winters) forecasting
        
        Args:
            df: DataFrame with stock data
            periods: Number of periods to forecast
            
        Returns:
            Series with forecasted values
        """
        try:
            prices = df['close'].values
            
            # Fit Exponential Smoothing model
            model = ExponentialSmoothing(
                prices,
                seasonal_periods=5,
                trend='add',
                seasonal='add',
                initialization_method='estimated'
            )
            fitted_model = model.fit()
            
            # Forecast
            forecast = fitted_model.forecast(steps=periods)
            
            return pd.Series(forecast)
        except Exception as e:
            print(f"Exponential Smoothing forecast error: {e}")
            return pd.Series(dtype=float)
    
    def moving_average_forecast(self, df: pd.DataFrame, periods: int, window: int = 20) -> pd.Series:
        """
        Simple moving average based forecast
        
        Args:
            df: DataFrame with stock data
            periods: Number of periods to forecast
            window: Moving average window
            
        Returns:
            Series with forecasted values
        """
        try:
            # Calculate trend from recent data
            recent_prices = df['close'].tail(window).values
            trend = (recent_prices[-1] - recent_prices[0]) / window
            
            # Project forward
            last_price = df['close'].iloc[-1]
            forecast = [last_price + (i + 1) * trend for i in range(periods)]
            
            return pd.Series(forecast)
        except Exception as e:
            print(f"Moving Average forecast error: {e}")
            return pd.Series(dtype=float)
    
    def claude_ai_forecast(self, df: pd.DataFrame, symbol: str, stats: Dict,
                          periods: int, forecast_horizon: str, sentiment_data: Optional[Dict] = None) -> Dict:
        """
        Use Claude AI to analyze data and provide forecast insights
        
        Args:
            df: DataFrame with stock data
            symbol: Stock ticker symbol
            stats: Statistics dictionary
            periods: Number of periods to forecast
            forecast_horizon: Forecast horizon description
            sentiment_data: News sentiment analysis data (optional)
            
        Returns:
            Dictionary with Claude's analysis
        """
        # Check if client is initialized
        if self.client is None:
            return {
                'forecast_mid': stats['current_price'],
                'confidence': 'low',
                'key_factors': ['Claude AI not available - no API key provided'],
                'risk_level': 'unknown',
                'recommendation': 'hold',
                'reasoning': 'Claude AI forecasting is not available. Please provide an Anthropic API key to enable AI-powered analysis.'
            }
        
        try:
            # Prepare data summary for Claude
            recent_data = df.tail(30)[['close', 'volume', 'MA_7', 'MA_21']].to_string()
            
            # Add sentiment data to prompt if available
            sentiment_section = ""
            if sentiment_data and sentiment_data.get('articles_analyzed', 0) > 0:
                basic = sentiment_data.get('basic_sentiment', {})
                ai_sent = sentiment_data.get('ai_sentiment', {})
                
                sentiment_section = f"""

NEWS SENTIMENT ANALYSIS (Last 5 Business Days):
- Articles Analyzed: {sentiment_data.get('articles_analyzed', 0)}
- Overall Sentiment: {basic.get('overall_sentiment', 'N/A').upper()}
- Sentiment Score: {basic.get('sentiment_score', 0):.3f}
- Positive Articles: {basic.get('positive_count', 0)}
- Negative Articles: {basic.get('negative_count', 0)}
- Neutral Articles: {basic.get('neutral_count', 0)}

AI Sentiment Analysis:
- Market Sentiment: {ai_sent.get('sentiment', 'N/A').upper()}
- Price Impact: {ai_sent.get('price_impact', 'N/A').upper()}
- Impact Magnitude: {ai_sent.get('impact_magnitude', 'N/A').upper()}
- Key Themes: {', '.join(ai_sent.get('key_themes', []))}
- AI Confidence: {ai_sent.get('confidence', 'N/A').upper()}
- Outlook: {ai_sent.get('outlook', 'N/A')}
"""
            
            prompt = f"""You are an expert financial analyst specializing in stock market forecasting. Analyze the following stock data and provide a detailed forecast.

Stock Symbol: {symbol}
Forecast Horizon: {forecast_horizon}
Number of Trading Days to Forecast: {periods}

Current Statistics:
- Current Price: ${stats['current_price']:.2f}
- Average Price (historical): ${stats['avg_price']:.2f}
- Volatility: {stats['volatility']:.4f}
- Trend: {stats['trend']}
- RSI: {stats['rsi']:.2f}
- 30-Day Price Change: {stats['price_change_30d']:.2f}%
- Volume Trend: {stats['volume_trend']:.2f}x average

Recent Price Data (last 30 days):
{recent_data}{sentiment_section}

Please provide:
1. Price forecast range (low, mid, high) for the end of the forecast period
2. Confidence level (low/medium/high)
3. Key factors influencing the forecast (including sentiment if available)
4. Risk assessment
5. Trading recommendation (buy/hold/sell)

Format your response as JSON with these exact keys: forecast_low, forecast_mid, forecast_high, confidence, key_factors (array), risk_level, recommendation, reasoning"""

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
                        max_tokens=2000,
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
                raise Exception(f"No Claude models available. Last error: {last_error}. "
                              f"Please check your Anthropic API key has access to Claude models at https://console.anthropic.com/")
            
            # Parse response
            # Handle different content block types from Claude API
            response_text = ""
            for block in message.content:
                if block.type == 'text':
                    response_text += block.text
            
            # Try to extract JSON from response
            import json
            import re
            
            # Find JSON in response
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                analysis = json.loads(json_match.group())
            else:
                # Fallback: create structured response from text
                analysis = {
                    'forecast_mid': stats['current_price'],
                    'confidence': 'medium',
                    'key_factors': ['Technical analysis', 'Historical trends'],
                    'risk_level': 'medium',
                    'recommendation': 'hold',
                    'reasoning': response_text
                }
            
            return analysis
            
        except Exception as e:
            print(f"Claude AI forecast error: {e}")
            return {
                'forecast_mid': stats['current_price'],
                'confidence': 'low',
                'key_factors': ['Error in AI analysis'],
                'risk_level': 'high',
                'recommendation': 'hold',
                'reasoning': f'Error: {str(e)}'
            }
    
    def ensemble_forecast(self, df: pd.DataFrame, symbol: str, periods: int,
                         forecast_horizon: str = "1-3 months", include_sentiment: bool = True) -> Dict:
        """
        Combine multiple forecasting methods for robust prediction
        
        Args:
            df: DataFrame with stock data
            symbol: Stock ticker symbol
            periods: Number of trading days to forecast
            forecast_horizon: Description of forecast period
            include_sentiment: Whether to include news sentiment analysis
            
        Returns:
            Dictionary with comprehensive forecast results
        """
        print(f"\n{'='*60}")
        print(f"  GENERATING FORECAST FOR {symbol}")
        print(f"  Horizon: {forecast_horizon} ({periods} trading days)")
        print(f"{'='*60}\n")
        
        # Prepare data
        print("📊 Analyzing historical data...")
        prepared_df, stats = self.prepare_data(df)
        
        # Get news sentiment if enabled
        sentiment_data = None
        if include_sentiment and self.sentiment_analyzer:
            print("\n" + "="*60)
            print("  NEWS SENTIMENT ANALYSIS")
            print("="*60)
            sentiment_data = self.sentiment_analyzer.get_comprehensive_sentiment(symbol, days=5)
            print("✓ Sentiment analysis complete\n")
        elif include_sentiment and not self.sentiment_analyzer:
            print("\n⚠️  Sentiment analysis not available (API keys required)\n")
        
        # Run statistical forecasts
        print("🔮 Running ARIMA forecast...")
        arima_forecast = self.arima_forecast(prepared_df, periods)
        
        print("📈 Running Exponential Smoothing forecast...")
        exp_forecast = self.exponential_smoothing_forecast(prepared_df, periods)
        
        print("📉 Running Moving Average forecast...")
        ma_forecast = self.moving_average_forecast(prepared_df, periods)
        
        # Get Claude AI analysis (with sentiment data if available)
        print("🤖 Consulting Claude AI for expert analysis...")
        claude_analysis = self.claude_ai_forecast(
            prepared_df, symbol, stats, periods, forecast_horizon, sentiment_data
        )
        
        # Combine forecasts (ensemble)
        forecasts = []
        if not arima_forecast.empty:
            forecasts.append(arima_forecast.iloc[-1])
        if not exp_forecast.empty:
            forecasts.append(exp_forecast.iloc[-1])
        if not ma_forecast.empty:
            forecasts.append(ma_forecast.iloc[-1])
        
        # Calculate ensemble statistics
        if forecasts:
            ensemble_mean = np.mean(forecasts)
            ensemble_std = np.std(forecasts)
            ensemble_low = ensemble_mean - 1.96 * ensemble_std
            ensemble_high = ensemble_mean + 1.96 * ensemble_std
        else:
            ensemble_mean = stats['current_price']
            ensemble_std = 0.0
            ensemble_low = ensemble_mean * 0.9
            ensemble_high = ensemble_mean * 1.1
        
        # Create forecast dates
        last_date = prepared_df.index[-1]
        forecast_dates = pd.bdate_range(start=last_date + timedelta(days=1), periods=periods)
        
        # Compile results
        results = {
            'symbol': symbol,
            'current_price': stats['current_price'],
            'forecast_horizon': forecast_horizon,
            'forecast_periods': periods,
            'forecast_dates': forecast_dates,
            'statistical_forecasts': {
                'arima': arima_forecast,
                'exponential_smoothing': exp_forecast,
                'moving_average': ma_forecast
            },
            'ensemble': {
                'mean': ensemble_mean,
                'low': ensemble_low,
                'high': ensemble_high,
                'std': ensemble_std if forecasts else 0
            },
            'claude_analysis': claude_analysis,
            'sentiment_analysis': sentiment_data,
            'statistics': stats,
            'prepared_data': prepared_df
        }
        
        print("\n✅ Forecast generation complete!")
        
        return results
    
    def display_forecast_summary(self, results: Dict):
        """
        Display a formatted summary of forecast results
        
        Args:
            results: Forecast results dictionary
        """
        print(f"\n{'='*70}")
        print(f"  FORECAST SUMMARY: {results['symbol']}")
        print(f"{'='*70}\n")
        
        print(f"📅 Forecast Period: {results['forecast_horizon']}")
        print(f"📊 Current Price: ${results['current_price']:.2f}")
        print(f"🎯 Forecast Target Date: {results['forecast_dates'][-1].strftime('%Y-%m-%d')}\n")
        
        # Display sentiment analysis if available
        if results.get('sentiment_analysis') and results['sentiment_analysis'].get('articles_analyzed', 0) > 0:
            print(f"{'─'*70}")
            print("NEWS SENTIMENT ANALYSIS (Last 5 Business Days)")
            print(f"{'─'*70}")
            
            sentiment = results['sentiment_analysis']
            basic = sentiment.get('basic_sentiment', {})
            ai_sent = sentiment.get('ai_sentiment', {})
            
            print(f"  Articles Analyzed: {sentiment.get('articles_analyzed', 0)}")
            print(f"  Overall Sentiment: {basic.get('overall_sentiment', 'N/A').upper()}")
            print(f"  Sentiment Score:   {basic.get('sentiment_score', 0):.3f}")
            print(f"  Distribution:      {basic.get('positive_count', 0)} Positive, "
                  f"{basic.get('negative_count', 0)} Negative, {basic.get('neutral_count', 0)} Neutral")
            
            if ai_sent:
                print(f"\n  AI Sentiment:      {ai_sent.get('sentiment', 'N/A').upper()}")
                print(f"  Price Impact:      {ai_sent.get('price_impact', 'N/A').upper()}")
                print(f"  Impact Magnitude:  {ai_sent.get('impact_magnitude', 'N/A').upper()}")
                if ai_sent.get('key_themes'):
                    print(f"  Key Themes:        {', '.join(ai_sent.get('key_themes', [])[:3])}")
            print()
        
        print(f"{'─'*70}")
        print("STATISTICAL MODELS FORECAST")
        print(f"{'─'*70}")
        
        ensemble = results['ensemble']
        print(f"  Ensemble Mean:     ${ensemble['mean']:.2f}")
        print(f"  95% Confidence:    ${ensemble['low']:.2f} - ${ensemble['high']:.2f}")
        print(f"  Expected Change:   {((ensemble['mean'] - results['current_price']) / results['current_price'] * 100):+.2f}%\n")
        
        print(f"{'─'*70}")
        print("CLAUDE AI ANALYSIS")
        print(f"{'─'*70}")
        
        claude = results['claude_analysis']
        print(f"  AI Forecast:       ${claude.get('forecast_mid', 'N/A')}")
        if 'forecast_low' in claude and 'forecast_high' in claude:
            print(f"  AI Range:          ${claude['forecast_low']} - ${claude['forecast_high']}")
        print(f"  Confidence:        {claude.get('confidence', 'N/A').upper()}")
        print(f"  Risk Level:        {claude.get('risk_level', 'N/A').upper()}")
        print(f"  Recommendation:    {claude.get('recommendation', 'N/A').upper()}\n")
        
        if 'key_factors' in claude:
            print("  Key Factors:")
            for factor in claude['key_factors']:
                print(f"    • {factor}")
        
        if 'reasoning' in claude:
            print(f"\n  Analysis:\n    {claude['reasoning'][:300]}...")
        
        print(f"\n{'='*70}\n")


# Made with Bob