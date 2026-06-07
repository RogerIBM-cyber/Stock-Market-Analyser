"""
Alpha Vantage API Client Module
Handles all interactions with the Alpha Vantage API
"""

import requests
import pandas as pd
from datetime import datetime, timedelta
from typing import Optional, Dict, Any


class AlphaVantageClient:
    """Client for interacting with Alpha Vantage API"""
    
    BASE_URL = "https://www.alphavantage.co/query"
    
    def __init__(self, api_key: str):
        """
        Initialize the Alpha Vantage client
        
        Args:
            api_key: Your Alpha Vantage API key
        """
        self.api_key = api_key
    
    def get_daily_data(self, symbol: str, outputsize: str = "compact") -> Optional[pd.DataFrame]:
        """
        Fetch daily time series data for a stock
        
        Args:
            symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
            outputsize: 'compact' (last 100 data points) or 'full' (20+ years)
        
        Returns:
            DataFrame with date index and OHLCV data, or None if error
        """
        params = {
            "function": "TIME_SERIES_DAILY",
            "symbol": symbol,
            "apikey": self.api_key,
            "outputsize": outputsize
        }
        
        try:
            response = requests.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            # Check for error messages
            if "Error Message" in data:
                print(f"Error: {data['Error Message']}")
                return None
            
            if "Note" in data:
                print(f"API Limit: {data['Note']}")
                return None
            
            if "Information" in data:
                print(f"API Information: {data['Information']}")
                return None
            
            # Extract time series data
            time_series_key = "Time Series (Daily)"
            if time_series_key not in data:
                print("Error: No time series data found in response")
                return None
            
            time_series = data[time_series_key]
            
            # Convert to DataFrame
            df = pd.DataFrame.from_dict(time_series, orient='index')
            df.index = pd.to_datetime(df.index)
            df = df.sort_index()
            
            # Rename columns for clarity
            df.columns = ['open', 'high', 'low', 'close', 'volume']
            
            # Convert to numeric types
            for col in df.columns:
                df[col] = pd.to_numeric(df[col])
            
            return df
            
        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error: {e}")
            return None
    
    def get_intraday_data(self, symbol: str, interval: str = "5min") -> Optional[pd.DataFrame]:
        """
        Fetch intraday time series data for a stock
        
        Args:
            symbol: Stock ticker symbol
            interval: Time interval ('1min', '5min', '15min', '30min', '60min')
        
        Returns:
            DataFrame with datetime index and OHLCV data, or None if error
        """
        params = {
            "function": "TIME_SERIES_INTRADAY",
            "symbol": symbol,
            "interval": interval,
            "apikey": self.api_key,
            "outputsize": "compact"
        }
        
        try:
            response = requests.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            # Check for error messages
            if "Error Message" in data:
                print(f"Error: {data['Error Message']}")
                return None
            
            if "Note" in data:
                print(f"API Limit: {data['Note']}")
                return None
            
            # Extract time series data
            time_series_key = f"Time Series ({interval})"
            if time_series_key not in data:
                print("Error: No time series data found in response")
                return None
            
            time_series = data[time_series_key]
            
            # Convert to DataFrame
            df = pd.DataFrame.from_dict(time_series, orient='index')
            df.index = pd.to_datetime(df.index)
            df = df.sort_index()
            
            # Rename columns
            df.columns = ['open', 'high', 'low', 'close', 'volume']
            
            # Convert to numeric types
            for col in df.columns:
                df[col] = pd.to_numeric(df[col])
            
            return df
            
        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error: {e}")
            return None
    
    def get_quote(self, symbol: str) -> Optional[Dict[str, Any]]:
        """
        Get current quote for a stock
        
        Args:
            symbol: Stock ticker symbol
        
        Returns:
            Dictionary with quote data, or None if error
        """
        params = {
            "function": "GLOBAL_QUOTE",
            "symbol": symbol,
            "apikey": self.api_key
        }
        
        try:
            response = requests.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if "Error Message" in data:
                print(f"Error: {data['Error Message']}")
                return None
            
            if "Note" in data:
                print(f"API Limit: {data['Note']}")
                return None
            
            if "Global Quote" in data:
                return data["Global Quote"]
            
            return None
            
        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error: {e}")
            return None

# Made with Bob
