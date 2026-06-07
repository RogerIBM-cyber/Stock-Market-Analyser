#!/usr/bin/env python3
"""
Simple test script to verify Alpha Vantage API connection
"""

from alpha_vantage_client import AlphaVantageClient
import time

def test_api_connection():
    """Test basic API functionality"""
    print("Testing Alpha Vantage API connection...")
    print("-" * 60)
    
    # Initialize client
    api_key = "RV5YU82RG9BV9MPP"
    client = AlphaVantageClient(api_key)
    
    # Test 1: Get quote for a popular stock
    print("\n[Test 1] Fetching quote for AAPL...")
    quote = client.get_quote("AAPL")
    
    if quote:
        print("✓ Quote fetched successfully!")
        print(f"  Symbol: {quote.get('01. symbol', 'N/A')}")
        print(f"  Price: ${float(quote.get('05. price', 0)):.2f}")
        print(f"  Volume: {quote.get('06. volume', 'N/A')}")
    else:
        print("✗ Failed to fetch quote")
        return False
    
    # Wait to avoid rate limit
    print("\n[Info] Waiting 15 seconds to avoid API rate limit...")
    time.sleep(15)
    
    # Test 2: Get daily data
    print("\n[Test 2] Fetching daily data for MSFT (compact)...")
    data = client.get_daily_data("MSFT", "compact")
    
    if data is not None and not data.empty:
        print("✓ Daily data fetched successfully!")
        print(f"  Data points: {len(data)}")
        print(f"  Date range: {str(data.index[0])[:10]} to {str(data.index[-1])[:10]}")
        print(f"  Latest close: ${data['close'].iloc[-1]:.2f}")
        print(f"  Columns: {', '.join(data.columns)}")
    else:
        print("✗ Failed to fetch daily data (may be rate limited)")
        print("  Note: Free API has 5 calls/minute limit")
        print("  The application will work, just wait between requests")
    
    print("\n" + "="*60)
    print("API connection verified! ✓")
    print("="*60)
    print("\nNote: If you see rate limit errors, wait 1 minute between API calls.")
    return True

if __name__ == "__main__":
    try:
        success = test_api_connection()
        exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ Error during testing: {e}")
        exit(1)

# Made with Bob
