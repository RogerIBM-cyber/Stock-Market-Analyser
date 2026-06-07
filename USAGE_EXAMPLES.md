# Stock Market Analyzer - Usage Examples

## Quick Start

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the application:**
```bash
python stock_analyzer.py
```

## Example Session

### Example 1: Analyzing Apple Stock (AAPL)

```
1. Select option [1] - Fetch Stock Data
2. Enter ticker: AAPL
3. Select duration: [1] for last 100 days
4. Wait for data to load
5. Select option [3] - Plot Price History
6. View the chart showing price and volume
```

### Example 2: Viewing Current Quote

```
1. Select option [2] - View Current Quote
2. Enter ticker: MSFT
3. See real-time price, change, and volume
```

### Example 3: Candlestick Chart

```
1. First fetch data (option [1]) for a stock
2. Select option [4] - Plot Candlestick Chart
3. Enter number of days (e.g., 30)
4. View OHLC candlestick chart
```

### Example 4: Moving Averages Analysis

```
1. Fetch stock data (option [1])
2. Select option [6] - Plot Moving Averages
3. Enter MA windows: 20,50,200
4. View price with 20-day, 50-day, and 200-day moving averages
```

## Popular Stock Tickers

### Technology
- AAPL - Apple Inc.
- MSFT - Microsoft Corporation
- GOOGL - Alphabet Inc. (Google)
- AMZN - Amazon.com Inc.
- META - Meta Platforms Inc. (Facebook)
- NVDA - NVIDIA Corporation
- TSLA - Tesla Inc.

### Finance
- JPM - JPMorgan Chase & Co.
- BAC - Bank of America Corp
- GS - Goldman Sachs Group Inc.
- V - Visa Inc.
- MA - Mastercard Inc.

### Healthcare
- JNJ - Johnson & Johnson
- UNH - UnitedHealth Group Inc.
- PFE - Pfizer Inc.
- ABBV - AbbVie Inc.

### Consumer
- WMT - Walmart Inc.
- HD - Home Depot Inc.
- NKE - Nike Inc.
- MCD - McDonald's Corp

## Tips

### API Rate Limits
- Free API: 5 calls per minute, 500 per day
- Wait 15-20 seconds between requests if you hit the limit
- Consider upgrading to premium for higher limits

### Best Practices
1. Start with compact data (100 days) for faster loading
2. Use full history only when needed for long-term analysis
3. Candlestick charts work best with 20-60 days of data
4. Moving averages need sufficient data (at least 200 days for 200-day MA)

### Chart Interpretation

**Price History Chart:**
- Green volume bars = price closed higher than open
- Red volume bars = price closed lower than open
- Shows overall trend and trading activity

**Candlestick Chart:**
- Green candles = bullish (close > open)
- Red candles = bearish (close < open)
- Wicks show high/low range
- Body shows open/close range

**Moving Averages:**
- Price above MA = potential uptrend
- Price below MA = potential downtrend
- MA crossovers can signal trend changes
- Common periods: 20 (short), 50 (medium), 200 (long)

## Troubleshooting

### "API Limit" Error
**Solution:** Wait 1 minute before making another request

### "No data available"
**Solution:** First fetch data using option [1]

### Chart doesn't display
**Solution:** 
- Check matplotlib installation: `pip install matplotlib`
- On macOS, you may need: `pip install pyobjc-framework-Cocoa`

### Invalid ticker symbol
**Solution:** Verify the ticker symbol on financial websites like Yahoo Finance or Google Finance

## Advanced Usage

### Analyzing Multiple Stocks
1. Analyze first stock completely
2. Use option [7] to change symbol
3. Fetch new data and analyze
4. Repeat for additional stocks

### Comparing Time Periods
1. Fetch compact data (100 days)
2. Analyze and save observations
3. Fetch full data (20+ years)
4. Compare long-term vs short-term trends

### Technical Analysis Workflow
1. Fetch full historical data
2. Plot price history to identify overall trend
3. Use candlestick chart for recent price action
4. Add moving averages to confirm trends
5. Look for support/resistance levels

## Sample Output

### Quote Display
```
============================================================
  Symbol: AAPL
  Price: $312.06
  Change: +2.45
  Change %: +0.79%
  Volume: 70026752
  Latest Trading Day: 2026-05-30
============================================================
```

### Data Fetch Success
```
✓ Successfully fetched 100 data points
  Date range: 2026-01-15 to 2026-05-30
  Latest close: $312.06
```

## Extension Ideas

The application is designed to be easily extended. Here are some ideas:

1. **Add Technical Indicators:**
   - RSI (Relative Strength Index)
   - MACD (Moving Average Convergence Divergence)
   - Bollinger Bands

2. **Add More Chart Types:**
   - Volume analysis charts
   - Comparison charts (multiple stocks)
   - Heatmaps

3. **Add Data Export:**
   - Export to CSV
   - Export to Excel
   - Save charts as images

4. **Add Alerts:**
   - Price alerts
   - Volume alerts
   - Moving average crossover alerts

5. **Add Portfolio Tracking:**
   - Track multiple stocks
   - Calculate portfolio value
   - Show portfolio performance