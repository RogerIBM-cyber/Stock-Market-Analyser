#!/usr/bin/env python3
"""
Stock Market Analyzer Application
Main entry point with interactive menu system
"""

import sys
from datetime import datetime, timedelta
from typing import Optional
from alpha_vantage_client import AlphaVantageClient
from visualizer import StockVisualizer
from stock_forecaster import StockForecaster


class StockAnalyzer:
    """Main application class for stock market analysis"""
    
    def __init__(self, api_key: str, anthropic_api_key: Optional[str] = None):
        """
        Initialize the Stock Analyzer
        
        Args:
            api_key: Alpha Vantage API key
            anthropic_api_key: Anthropic API key for Claude AI forecasting (optional)
        """
        self.client = AlphaVantageClient(api_key)
        self.visualizer = StockVisualizer()
        self.forecaster = StockForecaster(anthropic_api_key, api_key) if anthropic_api_key else None
        self.current_symbol = None
        self.current_data = None
        self.current_forecast = None
        self.alpha_vantage_key = api_key
    
    def display_menu(self):
        """Display the main menu"""
        print("\n" + "="*60)
        print("           STOCK MARKET ANALYZER")
        print("="*60)
        print("\n[1] Fetch Stock Data")
        print("[2] View Current Quote")
        print("[3] Plot Price History")
        print("[4] Plot Candlestick Chart")
        print("[5] Plot Price Comparison (OHLC)")
        print("[6] Plot Moving Averages")
        print("[7] Generate Stock Forecast (AI-Powered) 🔮")
        print("[8] View Forecast Chart")
        print("[9] View Forecast Comparison")
        print("[10] Change Stock Symbol")
        print("[11] Exit")
        print("\n" + "-"*60)
    
    def get_user_choice(self) -> str:
        """Get user menu choice"""
        choice = input("\nEnter your choice (1-11): ").strip()
        return choice
    
    def fetch_stock_data(self):
        """Fetch stock data from Alpha Vantage"""
        if not self.current_symbol:
            symbol = input("\nEnter stock ticker symbol (e.g., AAPL, MSFT): ").strip().upper()
            if not symbol:
                print("Error: Symbol cannot be empty")
                return
            self.current_symbol = symbol
        
        print(f"\nFetching data for {self.current_symbol}...")
        
        # Ask for duration
        print("\nSelect duration:")
        print("[1] Last 100 days (compact) - Free")
        print("[2] Full history (20+ years) - Premium Feature ⭐")
        duration_choice = input("Enter choice (1-2): ").strip()
        
        if duration_choice == "2":
            print("\n⚠️  Note: Full history is a premium Alpha Vantage feature.")
            print("   Your free API key only supports the last 100 days.")
            print("   Visit https://www.alphavantage.co/premium/ to upgrade.")
            confirm = input("\nTry anyway? (y/n): ").strip().lower()
            if confirm != 'y':
                print("Using compact mode (last 100 days) instead.")
                outputsize = "compact"
            else:
                outputsize = "full"
        else:
            outputsize = "compact"
        
        # Fetch data
        self.current_data = self.client.get_daily_data(self.current_symbol, outputsize)
        
        if self.current_data is not None:
            print(f"\n✓ Successfully fetched {len(self.current_data)} data points")
            print(f"  Date range: {str(self.current_data.index[0])[:10]} to {str(self.current_data.index[-1])[:10]}")
            print(f"  Latest close: ${self.current_data['close'].iloc[-1]:.2f}")
        else:
            print("\n✗ Failed to fetch data")
    
    def view_current_quote(self):
        """Display current stock quote"""
        if not self.current_symbol:
            symbol = input("\nEnter stock ticker symbol: ").strip().upper()
            if not symbol:
                print("Error: Symbol cannot be empty")
                return
            self.current_symbol = symbol
        
        print(f"\nFetching quote for {self.current_symbol}...")
        quote = self.client.get_quote(self.current_symbol)
        
        if quote:
            print("\n" + "="*60)
            print(f"  Symbol: {quote.get('01. symbol', 'N/A')}")
            print(f"  Price: ${float(quote.get('05. price', 0)):.2f}")
            print(f"  Change: {quote.get('09. change', 'N/A')}")
            print(f"  Change %: {quote.get('10. change percent', 'N/A')}")
            print(f"  Volume: {quote.get('06. volume', 'N/A')}")
            print(f"  Latest Trading Day: {quote.get('07. latest trading day', 'N/A')}")
            print("="*60)
        else:
            print("\n✗ Failed to fetch quote")
    
    def plot_price_history(self):
        """Plot stock price history"""
        if self.current_data is None or self.current_symbol is None:
            print("\n✗ No data available. Please fetch stock data first (option 1)")
            return
        
        print(f"\nGenerating price history chart for {self.current_symbol}...")
        self.visualizer.plot_price_history(self.current_data, self.current_symbol)
    
    def plot_candlestick(self):
        """Plot candlestick chart"""
        if self.current_data is None or self.current_symbol is None:
            print("\n✗ No data available. Please fetch stock data first (option 1)")
            return
        
        # Ask for number of days to display
        try:
            days = input("\nEnter number of days to display (default: 30): ").strip()
            days = int(days) if days else 30
            data_subset = self.current_data.tail(days)
        except ValueError:
            print("Invalid input. Using last 30 days.")
            data_subset = self.current_data.tail(30)
        
        print(f"\nGenerating candlestick chart for {self.current_symbol}...")
        self.visualizer.plot_candlestick(data_subset, self.current_symbol)
    
    def plot_comparison(self):
        """Plot OHLC comparison"""
        if self.current_data is None or self.current_symbol is None:
            print("\n✗ No data available. Please fetch stock data first (option 1)")
            return
        
        print(f"\nGenerating OHLC comparison chart for {self.current_symbol}...")
        self.visualizer.plot_comparison(self.current_data, self.current_symbol)
    
    def plot_moving_averages(self):
        """Plot price with moving averages"""
        if self.current_data is None or self.current_symbol is None:
            print("\n✗ No data available. Please fetch stock data first (option 1)")
            return
        
        # Ask for MA windows
        try:
            windows_input = input("\nEnter MA windows (comma-separated, e.g., 20,50,200): ").strip()
            if windows_input:
                windows = [int(w.strip()) for w in windows_input.split(',')]
            else:
                windows = [20, 50]
        except ValueError:
            print("Invalid input. Using default windows: 20, 50")
            windows = [20, 50]
        
        print(f"\nGenerating moving averages chart for {self.current_symbol}...")
        self.visualizer.plot_moving_averages(self.current_data, self.current_symbol, windows)
    
    def generate_forecast(self):
        """Generate AI-powered stock forecast"""
        if not self.forecaster:
            print("\n✗ Forecasting is not available. Please provide an Anthropic API key.")
            return
        
        if self.current_data is None or self.current_symbol is None:
            print("\n✗ No data available. Please fetch stock data first (option 1)")
            return
        
        # Ask for forecast period
        print("\nSelect forecast period:")
        print("[1] 1 month (≈21 trading days)")
        print("[2] 2 months (≈42 trading days)")
        print("[3] 3 months (≈63 trading days)")
        print("[4] Custom period")
        
        period_choice = input("Enter choice (1-4): ").strip()
        
        if period_choice == '1':
            periods = 21
            horizon = "1 month"
        elif period_choice == '2':
            periods = 42
            horizon = "2 months"
        elif period_choice == '3':
            periods = 63
            horizon = "3 months"
        elif period_choice == '4':
            try:
                periods = int(input("Enter number of trading days to forecast: ").strip())
                if periods <= 0 or periods > 252:
                    print("Invalid period. Using 63 days (3 months).")
                    periods = 63
                    horizon = "3 months"
                else:
                    horizon = f"{periods} trading days"
            except ValueError:
                print("Invalid input. Using 63 days (3 months).")
                periods = 63
                horizon = "3 months"
        else:
            print("Invalid choice. Using 63 days (3 months).")
            periods = 63
            horizon = "3 months"
        
        # Ask about sentiment analysis
        include_sentiment = False
        if self.forecaster.sentiment_analyzer:
            print("\n📰 Include news sentiment analysis? (Last 5 business days)")
            sentiment_choice = input("Enter (y/n, default: y): ").strip().lower()
            include_sentiment = sentiment_choice != 'n'
        
        print(f"\n🔮 Generating {horizon} forecast for {self.current_symbol}...")
        if include_sentiment:
            print("📰 Including news sentiment analysis...")
        print("This may take a moment...\n")
        
        # Generate forecast
        self.current_forecast = self.forecaster.ensemble_forecast(
            self.current_data, self.current_symbol, periods, horizon, include_sentiment
        )
        
        # Display summary
        if self.current_forecast:
            self.forecaster.display_forecast_summary(self.current_forecast)
    
    def view_forecast_chart(self):
        """Display forecast visualization"""
        if self.current_forecast is None:
            print("\n✗ No forecast available. Please generate a forecast first (option 7)")
            return
        
        if self.current_data is None or self.current_symbol is None:
            print("\n✗ No data available. Please fetch stock data first (option 1)")
            return
        
        print(f"\nGenerating forecast chart for {self.current_symbol}...")
        self.visualizer.plot_forecast(
            self.current_data, self.current_forecast, self.current_symbol
        )
    
    def view_forecast_comparison(self):
        """Display forecast methods comparison"""
        if self.current_forecast is None:
            print("\n✗ No forecast available. Please generate a forecast first (option 7)")
            return
        
        if self.current_symbol is None:
            print("\n✗ No symbol available. Please fetch stock data first (option 1)")
            return
        
        print(f"\nGenerating forecast comparison for {self.current_symbol}...")
        self.visualizer.plot_forecast_comparison(
            self.current_forecast, self.current_symbol
        )
    
    def change_symbol(self):
        """Change the current stock symbol"""
        symbol = input("\nEnter new stock ticker symbol: ").strip().upper()
        if symbol:
            self.current_symbol = symbol
            self.current_data = None
            self.current_forecast = None
            print(f"\n✓ Symbol changed to {self.current_symbol}")
            print("  Note: You need to fetch data again (option 1)")
        else:
            print("Error: Symbol cannot be empty")
    
    def run(self):
        """Main application loop"""
        print("\n" + "="*60)
        print("  Welcome to Stock Market Analyzer!")
        print("  Powered by Alpha Vantage API & Claude AI")
        print("="*60)
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == '1':
                self.fetch_stock_data()
            elif choice == '2':
                self.view_current_quote()
            elif choice == '3':
                self.plot_price_history()
            elif choice == '4':
                self.plot_candlestick()
            elif choice == '5':
                self.plot_comparison()
            elif choice == '6':
                self.plot_moving_averages()
            elif choice == '7':
                self.generate_forecast()
            elif choice == '8':
                self.view_forecast_chart()
            elif choice == '9':
                self.view_forecast_comparison()
            elif choice == '10':
                self.change_symbol()
            elif choice == '11':
                print("\n" + "="*60)
                print("  Thank you for using Stock Market Analyzer!")
                print("="*60 + "\n")
                sys.exit(0)
            else:
                print("\n✗ Invalid choice. Please enter a number between 1 and 11.")
            
            input("\nPress Enter to continue...")


def main():
    """Main entry point"""
    # Load environment variables from .env file if it exists
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass  # python-dotenv not installed, skip
    
    # API Keys
    ALPHA_VANTAGE_API_KEY = "RV5YU82RG9BV9MPP"
    
    # Anthropic API key for Claude AI forecasting
    # Get from environment variable or set directly
    import os
    ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY', None)
    
    # If no API key is set, prompt user
    if not ANTHROPIC_API_KEY:
        print("\n" + "="*60)
        print("  ANTHROPIC API KEY SETUP")
        print("="*60)
        print("\nTo enable AI-powered forecasting, please provide your Anthropic API key.")
        print("You can get one at: https://console.anthropic.com/")
        print("\nOptions:")
        print("1. Enter API key now")
        print("2. Skip (forecasting will be disabled)")
        
        choice = input("\nEnter choice (1-2): ").strip()
        if choice == '1':
            ANTHROPIC_API_KEY = input("Enter your Anthropic API key: ").strip()
            if not ANTHROPIC_API_KEY:
                print("\n⚠️  No API key provided. Forecasting will be disabled.")
                ANTHROPIC_API_KEY = None
        else:
            print("\n⚠️  Forecasting will be disabled.")
            ANTHROPIC_API_KEY = None
    
    # Create and run the application
    app = StockAnalyzer(ALPHA_VANTAGE_API_KEY, ANTHROPIC_API_KEY)
    
    try:
        app.run()
    except KeyboardInterrupt:
        print("\n\n" + "="*60)
        print("  Application interrupted by user")
        print("="*60 + "\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

# Made with Bob
