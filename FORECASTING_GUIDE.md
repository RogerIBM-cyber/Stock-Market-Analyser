# Stock Forecasting Guide 🔮

## Overview

The Stock Analyzer now includes advanced AI-powered forecasting capabilities that combine multiple statistical models with Claude AI's expert analysis to predict stock prices 1-3 months into the future.

## Quick Start

### 1. Setup

Ensure you have an Anthropic API key:
```bash
# Set as environment variable (recommended)
export ANTHROPIC_API_KEY='your-api-key-here'

# Or enter when prompted by the application
```

Get your free API key at: https://console.anthropic.com/

### 2. Run the Application

```bash
python3 stock_analyzer.py
```

### 3. Generate Your First Forecast

1. **Fetch Historical Data** (Menu Option 1)
   - Enter a stock ticker (e.g., AAPL, MSFT, TSLA)
   - Choose "full" for better accuracy (more historical data)

2. **Generate Forecast** (Menu Option 7)
   - Select forecast period:
     - 1 month (≈21 trading days)
     - 2 months (≈42 trading days)
     - 3 months (≈63 trading days)
     - Custom period
   - Wait for analysis (typically 10-30 seconds)

3. **View Results**
   - Review the comprehensive forecast summary
   - Check Claude AI's analysis and recommendations
   - View confidence levels and risk assessment

4. **Visualize Forecast** (Menu Option 8)
   - See historical prices with forecast projection
   - View 95% confidence intervals
   - Compare individual model predictions

5. **Compare Methods** (Menu Option 9)
   - Bar chart comparing all forecasting methods
   - See how different models agree or disagree

## Understanding the Forecast

### Statistical Models

#### ARIMA (AutoRegressive Integrated Moving Average)
- **What it does**: Analyzes patterns in historical price movements
- **Best for**: Stocks with clear trends and patterns
- **Limitations**: Assumes past patterns continue

#### Exponential Smoothing (Holt-Winters)
- **What it does**: Gives more weight to recent price movements
- **Best for**: Stocks with seasonal patterns
- **Limitations**: May overreact to recent volatility

#### Moving Average Trend
- **What it does**: Projects recent price trends forward
- **Best for**: Stable, trending stocks
- **Limitations**: Simple, may miss complex patterns

### Ensemble Forecast

The ensemble combines all statistical models to provide:
- **Mean Prediction**: Average of all models
- **95% Confidence Interval**: Range where price is likely to fall
- **Standard Deviation**: Measure of forecast uncertainty

**Interpretation**:
- Narrow confidence band = Higher confidence
- Wide confidence band = Higher uncertainty
- Models in agreement = More reliable forecast

### Claude AI Analysis

Claude provides:

1. **Price Target**: AI-generated forecast based on comprehensive analysis
2. **Confidence Level**:
   - **High**: Strong indicators, clear trends
   - **Medium**: Mixed signals, moderate uncertainty
   - **Low**: High volatility, conflicting indicators

3. **Risk Assessment**:
   - **Low**: Stable stock, predictable patterns
   - **Medium**: Normal market volatility
   - **High**: Significant uncertainty, external factors

4. **Trading Recommendation**:
   - **Buy**: Positive outlook, upward trend expected
   - **Hold**: Maintain position, wait for clarity
   - **Sell**: Negative outlook, downward trend expected

5. **Key Factors**: Specific indicators influencing the forecast
6. **Reasoning**: Detailed explanation of the analysis

## Best Practices

### Data Requirements

✅ **Recommended**:
- At least 100 days of historical data
- Use "full" data option for better accuracy
- Stable, liquid stocks (high trading volume)

❌ **Avoid**:
- Newly listed stocks (IPOs)
- Penny stocks with erratic movements
- Stocks with recent major news events

### Forecast Periods

- **1 Month**: Most accurate, good for short-term trading
- **2 Months**: Balanced accuracy and planning horizon
- **3 Months**: Longer view, higher uncertainty

### Interpreting Results

1. **Check Confidence Levels**
   - Only act on medium-high confidence forecasts
   - Low confidence = wait for more data

2. **Compare Models**
   - Models in agreement = stronger signal
   - Models diverging = higher uncertainty

3. **Consider Context**
   - Check recent news about the company
   - Consider broader market conditions
   - Review sector trends

4. **Use Multiple Timeframes**
   - Generate forecasts for different periods
   - Look for consistent patterns

## Example Workflow

### Conservative Investor

```
1. Fetch full historical data for blue-chip stock (e.g., AAPL)
2. Generate 3-month forecast
3. Check confidence level (aim for medium-high)
4. Review Claude AI recommendation
5. If "Buy" or "Hold" with high confidence:
   - View forecast chart
   - Check confidence bands are narrow
   - Compare with other analysis tools
6. Make informed decision
```

### Active Trader

```
1. Fetch recent data (compact) for target stock
2. Generate 1-month forecast
3. Review all model predictions
4. Check for model agreement
5. View forecast comparison chart
6. If models align and confidence is high:
   - Consider short-term position
   - Set stop-loss based on confidence bands
7. Monitor regularly
```

## Technical Indicators Explained

The forecasting engine calculates these automatically:

### Moving Averages (MA)
- **7-day MA**: Very short-term trend
- **21-day MA**: Short-term trend (≈1 month)
- **50-day MA**: Medium-term trend (≈2.5 months)

**Interpretation**:
- Price above MA = Bullish
- Price below MA = Bearish
- MA crossovers = Potential trend changes

### RSI (Relative Strength Index)
- Range: 0-100
- **Above 70**: Overbought (potential sell signal)
- **Below 30**: Oversold (potential buy signal)
- **50**: Neutral

### MACD (Moving Average Convergence Divergence)
- Measures momentum
- **Positive**: Bullish momentum
- **Negative**: Bearish momentum
- **Crossovers**: Potential trend changes

### Volatility
- Measures price fluctuation
- **High volatility**: Riskier, wider confidence bands
- **Low volatility**: Stable, narrower confidence bands

## Troubleshooting

### "Forecasting is not available"
**Solution**: Provide Anthropic API key
```bash
export ANTHROPIC_API_KEY='your-key'
```

### Forecast seems inaccurate
**Possible causes**:
- Insufficient historical data (fetch more)
- Recent major news/events (wait for stability)
- High volatility stock (expect wider bands)
- Market conditions changed (regenerate forecast)

### Models show very different predictions
**Interpretation**: High uncertainty
**Action**: 
- Wait for more data
- Consider shorter forecast period
- Check for recent news/events

### Claude AI timeout
**Solutions**:
- Check internet connection
- Verify API key is valid
- Try again (temporary API issue)

## Limitations & Disclaimers

### What Forecasts CAN Do
✅ Identify trends based on historical patterns
✅ Provide statistical probability ranges
✅ Combine multiple analytical approaches
✅ Offer data-driven insights

### What Forecasts CANNOT Do
❌ Predict unexpected events (earnings surprises, news)
❌ Account for market crashes or black swan events
❌ Guarantee future performance
❌ Replace comprehensive financial analysis

### Important Reminders

⚠️ **Past performance does not guarantee future results**

⚠️ **Forecasts are probabilistic, not deterministic**

⚠️ **Always use multiple sources of information**

⚠️ **Consult financial advisors for investment decisions**

⚠️ **Never invest more than you can afford to lose**

## Advanced Tips

### Improving Forecast Accuracy

1. **Use Longer Historical Data**
   - More data = better pattern recognition
   - Minimum 100 days, prefer 200+

2. **Regular Updates**
   - Regenerate forecasts weekly
   - Track accuracy over time
   - Adjust strategy based on results

3. **Combine with Other Analysis**
   - Fundamental analysis (P/E ratio, earnings)
   - News sentiment
   - Sector trends
   - Economic indicators

4. **Track Model Performance**
   - Note which models are most accurate for specific stocks
   - Some stocks are more predictable than others
   - Adjust confidence based on historical accuracy

### Portfolio Strategy

1. **Diversification**
   - Forecast multiple stocks
   - Compare risk/reward profiles
   - Balance high and low volatility

2. **Risk Management**
   - Use confidence bands for stop-loss levels
   - Position size based on confidence level
   - Higher uncertainty = smaller position

3. **Timing**
   - Generate forecasts at regular intervals
   - Look for consistent signals across timeframes
   - Avoid acting on single forecasts

## Support & Resources

### Getting Help
- Check README.md for general usage
- Review USAGE_EXAMPLES.md for more examples
- Check GitHub issues for known problems

### API Resources
- Alpha Vantage: https://www.alphavantage.co/documentation/
- Anthropic Claude: https://docs.anthropic.com/

### Learning More
- Time series forecasting: statsmodels documentation
- Technical analysis: Investopedia
- Machine learning for finance: scikit-learn tutorials

## Version Information

**Current Version**: 2.0
**Forecasting Models**: ARIMA, Exponential Smoothing, Moving Average, Claude AI
**Last Updated**: 2026-05-31

---

**Remember**: This tool is for educational and informational purposes. Always do your own research and consult with financial professionals before making investment decisions.