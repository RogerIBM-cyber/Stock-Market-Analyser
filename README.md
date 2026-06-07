# Stock Market Analyzer with AI-Powered Forecasting 🔮

A Python application for analyzing stock market data using the Alpha Vantage API with advanced AI-powered forecasting capabilities using Claude AI. This application provides an interactive menu system to fetch stock data, view quotes, visualize stock performance, and generate sophisticated price forecasts.

## Features

### Data Analysis
- **Fetch Stock Data**: Retrieve historical daily stock data (compact or full history)
- **Current Quote**: Get real-time stock quotes with price, change, and volume
- **Price History Chart**: Visualize closing prices with volume bars
- **Candlestick Chart**: View OHLC data in candlestick format
- **OHLC Comparison**: Compare Open, High, Low, and Close prices
- **Moving Averages**: Plot price with customizable moving averages

### AI-Powered Forecasting 🚀
- **Advanced Forecasting**: Generate 1-3 month price forecasts using multiple methods
- **Claude AI Integration**: Leverage Claude 3.5 Sonnet for expert market analysis
- **News Sentiment Analysis** 📰: Analyze recent news sentiment (last 5 business days)
- **Ensemble Methods**: Combines ARIMA, Exponential Smoothing, and Moving Average models
- **Confidence Intervals**: 95% confidence bands for forecast reliability
- **Visual Comparisons**: Compare different forecasting methods side-by-side
- **Risk Assessment**: AI-powered risk analysis and trading recommendations

## Requirements

- Python 3.7 or higher
- Required packages (see requirements.txt):
  - requests
  - pandas
  - matplotlib
  - python-dateutil
  - anthropic (for AI forecasting)
  - numpy
  - scikit-learn
  - statsmodels

## Installation

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Set up API keys:
   - **Alpha Vantage API**: Already included in the code
   - **Anthropic API** (for forecasting):
     - Get your free API key at https://console.anthropic.com/
     - Set as environment variable: `export ANTHROPIC_API_KEY='your-key-here'`
     - Or enter when prompted by the application

## Usage

Run the application:
```bash
python stock_analyzer.py
```

### Menu Options

1. **Fetch Stock Data**: Enter a stock ticker symbol (e.g., AAPL, MSFT, GOOGL) and choose duration
2. **View Current Quote**: Get the latest quote for a stock
3. **Plot Price History**: Display closing price and volume over time
4. **Plot Candlestick Chart**: View OHLC data in candlestick format (specify number of days)
5. **Plot Price Comparison**: Compare Open, High, Low, and Close prices
6. **Plot Moving Averages**: Add moving averages to price chart (customize windows)
7. **Generate Stock Forecast** 🔮: AI-powered price forecasting (1-3 months)
8. **View Forecast Chart**: Visualize forecast with confidence intervals
9. **View Forecast Comparison**: Compare different forecasting methods
10. **Change Stock Symbol**: Switch to a different stock ticker
11. **Exit**: Close the application

### Example Workflow

#### Basic Analysis
1. Start the application
2. Select option 1 to fetch stock data
3. Enter a ticker symbol (e.g., "AAPL")
4. Choose duration (compact for last 100 days, full for 20+ years)
5. Select option 3 to view the price history chart
6. Explore other visualization options

#### AI-Powered Forecasting
1. Fetch stock data first (option 1)
2. Select option 7 to generate forecast
3. Choose forecast period (1, 2, or 3 months)
4. Wait for AI analysis (combines multiple models + Claude AI)
5. Review the comprehensive forecast summary
6. Select option 8 to visualize the forecast with confidence bands
7. Select option 9 to compare different forecasting methods

## Project Structure

```
StockAnalyzer/
├── stock_analyzer.py              # Main application with menu system
├── alpha_vantage_client.py        # Alpha Vantage API client
├── visualizer.py                  # Chart and graph generation
├── stock_forecaster.py            # AI-powered forecasting engine
├── news_sentiment_analyzer.py     # News sentiment analysis module
├── requirements.txt               # Python dependencies
├── README.md                      # This file
├── SENTIMENT_ANALYSIS_GUIDE.md    # Sentiment analysis documentation
├── FORECASTING_GUIDE.md           # Forecasting documentation
├── API_SETUP.md                   # API key setup guide
└── USAGE_EXAMPLES.md              # Usage examples
```

## Forecasting Methods

The application uses an **ensemble approach** combining multiple forecasting techniques:

### 1. ARIMA (AutoRegressive Integrated Moving Average)
- Statistical model for time series forecasting
- Captures trends and patterns in historical data
- Parameters: (5, 1, 2) - optimized for stock data

### 2. Exponential Smoothing (Holt-Winters)
- Weighted average giving more importance to recent observations
- Handles trend and seasonality
- Adaptive to changing market conditions

### 3. Moving Average Trend Projection
- Simple but effective baseline method
- Projects recent price trends forward
- Provides conservative estimates

### 4. News Sentiment Analysis 📰
- Fetches recent news articles (last 5 business days)
- Analyzes sentiment using Alpha Vantage News API
- AI-powered theme extraction and impact assessment
- Identifies key market drivers and trends
- Integrates sentiment into forecast models

### 5. Claude AI Analysis 🤖
- Advanced LLM-powered market analysis
- Considers technical indicators (RSI, MACD, volatility)
- Incorporates news sentiment when available
- Provides confidence levels and risk assessment
- Generates trading recommendations
- Explains key factors influencing the forecast

### 6. Ensemble Forecast
- Combines all statistical models
- Calculates mean and 95% confidence intervals
- More robust than any single method
- Reduces individual model biases

## Technical Indicators Calculated

The forecasting engine automatically calculates and analyzes:

- **Moving Averages**: 7-day, 21-day, 50-day
- **RSI (Relative Strength Index)**: 14-period momentum indicator
- **MACD (Moving Average Convergence Divergence)**: Trend-following indicator
- **Volatility**: 21-day rolling standard deviation of returns
- **Volume Trends**: Comparison to historical average

## Forecast Output

The forecast provides:

1. **Statistical Forecast Range**
   - Ensemble mean prediction
   - 95% confidence interval (low/high bounds)
   - Expected percentage change

2. **Claude AI Analysis**
   - AI-generated price target
   - Confidence level (low/medium/high)
   - Risk assessment
   - Trading recommendation (buy/hold/sell)
   - Key factors influencing the forecast
   - Detailed reasoning

3. **Visual Charts**
   - Historical prices with forecast projection
   - Confidence bands
   - Individual model forecasts
   - Method comparison bar chart

## API Keys

### Alpha Vantage API
The application uses Alpha Vantage API with the key: `RV5YU82RG9BV9MPP`

**Note**: Free API keys have rate limits (5 API calls per minute, 500 per day). If you need higher limits, consider getting a premium API key from [Alpha Vantage](https://www.alphavantage.co/support/#api-key).

### Anthropic API (for Forecasting)
To use the AI forecasting feature, you need an Anthropic API key:
- Sign up at https://console.anthropic.com/
- Free tier includes credits for testing
- Set as environment variable or enter when prompted

## Troubleshooting

### API Rate Limit Exceeded
If you see "API Limit" messages, wait a minute before making another request.

### No Data Returned
- Verify the stock ticker symbol is correct
- Check your internet connection
- Ensure the API key is valid

### Chart Not Displaying
- Make sure matplotlib is properly installed
- On some systems, you may need to install additional backends for matplotlib

### Forecasting Errors
- **"Forecasting is not available"**: Provide an Anthropic API key
- **ARIMA/Exponential Smoothing errors**: May occur with insufficient data; the ensemble will use available methods
- **Claude AI timeout**: Check your internet connection and API key validity

### Installation Issues
If you encounter issues installing dependencies:
```bash
# Install packages individually
pip install requests pandas matplotlib python-dateutil
pip install anthropic numpy scikit-learn statsmodels
```

## Important Notes

⚠️ **Disclaimer**: This tool is for educational and informational purposes only. Stock market forecasts are inherently uncertain and should not be used as the sole basis for investment decisions. Always conduct thorough research and consult with financial advisors before making investment decisions.

📊 **Data Quality**: Forecasts are only as good as the historical data provided. Ensure you fetch sufficient historical data (at least 100 days recommended) for better forecast accuracy.

🤖 **AI Limitations**: While Claude AI provides sophisticated analysis, it cannot predict unforeseen market events, news, or external factors that may significantly impact stock prices.

## License

This project is provided as-is for educational and personal use.

## Credits

- Stock data provided by [Alpha Vantage](https://www.alphavantage.co/)
- AI forecasting powered by [Anthropic Claude](https://www.anthropic.com/)
- Built with Python, pandas, matplotlib, scikit-learn, and statsmodels
- Statistical models: ARIMA, Exponential Smoothing (Holt-Winters)

## Version History

### v2.1 - News Sentiment Analysis (Current)
- **NEW**: Added news sentiment analysis for last 5 business days
- **NEW**: AI-powered sentiment analysis using Claude
- **NEW**: Integration of sentiment data into forecasts
- **NEW**: Comprehensive sentiment analysis guide
- Enhanced forecast accuracy with real-time market sentiment
- Improved API key management with .env support

### v2.0 - AI-Powered Forecasting
- Added Claude AI integration for expert market analysis
- Implemented ensemble forecasting with multiple statistical models
- Added ARIMA and Exponential Smoothing forecasting
- Created comprehensive forecast visualization
- Added technical indicators (RSI, MACD, volatility)
- Enhanced menu system with forecasting options

### v1.0 - Basic Analysis
- Initial release with data fetching and visualization
- Basic charting capabilities
- Moving averages and candlestick charts