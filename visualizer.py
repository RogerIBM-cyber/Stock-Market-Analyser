"""
Stock Data Visualization Module
Handles all chart and graph generation
"""

import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime
from typing import Optional


class StockVisualizer:
    """Handles visualization of stock market data"""
    
    @staticmethod
    def plot_price_history(df: pd.DataFrame, symbol: str, title: Optional[str] = None):
        """
        Plot stock price history with volume
        
        Args:
            df: DataFrame with stock data (must have 'close' and 'volume' columns)
            symbol: Stock ticker symbol
            title: Optional custom title
        """
        if df is None or df.empty:
            print("No data to plot")
            return
        
        # Create figure with two subplots
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), 
                                        gridspec_kw={'height_ratios': [3, 1]})
        
        # Plot closing price
        ax1.plot(df.index, df['close'], linewidth=2, color='#2E86AB', label='Close Price')
        ax1.set_ylabel('Price ($)', fontsize=12, fontweight='bold')
        ax1.set_title(title or f'{symbol} Stock Price History', 
                     fontsize=14, fontweight='bold', pad=20)
        ax1.grid(True, alpha=0.3)
        ax1.legend(loc='upper left')
        
        # Add price statistics
        current_price = df['close'].iloc[-1]
        price_change = df['close'].iloc[-1] - df['close'].iloc[0]
        price_change_pct = (price_change / df['close'].iloc[0]) * 100
        
        stats_text = f'Current: ${current_price:.2f} | Change: ${price_change:.2f} ({price_change_pct:+.2f}%)'
        ax1.text(0.02, 0.98, stats_text, transform=ax1.transAxes,
                fontsize=10, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        # Plot volume
        colors = ['green' if df['close'].iloc[i] >= df['open'].iloc[i] 
                 else 'red' for i in range(len(df))]
        ax2.bar(df.index, df['volume'], color=colors, alpha=0.6, width=0.8)
        ax2.set_ylabel('Volume', fontsize=12, fontweight='bold')
        ax2.set_xlabel('Date', fontsize=12, fontweight='bold')
        ax2.grid(True, alpha=0.3)
        
        # Format x-axis
        plt.xticks(rotation=45, ha='right')
        
        # Adjust layout
        plt.tight_layout()
        plt.show()
    
    @staticmethod
    def plot_candlestick(df: pd.DataFrame, symbol: str, title: Optional[str] = None):
        """
        Plot candlestick chart
        
        Args:
            df: DataFrame with OHLC data
            symbol: Stock ticker symbol
            title: Optional custom title
        """
        if df is None or df.empty:
            print("No data to plot")
            return
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Determine colors
        colors = ['green' if close >= open_price else 'red' 
                 for close, open_price in zip(df['close'], df['open'])]
        
        # Plot candlesticks
        for i, (idx, row) in enumerate(df.iterrows()):
            # Draw the high-low line
            ax.plot([i, i], [row['low'], row['high']], 
                   color='black', linewidth=1)
            
            # Draw the open-close box
            height = abs(float(row['close']) - float(row['open']))
            bottom = min(float(row['open']), float(row['close']))
            ax.bar(i, height, bottom=bottom, width=0.6, 
                  color=colors[i], alpha=0.8, edgecolor='black', linewidth=0.5)
        
        ax.set_ylabel('Price ($)', fontsize=12, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12, fontweight='bold')
        ax.set_title(title or f'{symbol} Candlestick Chart', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.grid(True, alpha=0.3)
        
        # Set x-axis labels
        step = max(1, len(df) // 10)
        ax.set_xticks(range(0, len(df), step))
        date_labels = [str(df.index[i])[:10] for i in range(0, len(df), step)]
        ax.set_xticklabels(date_labels, rotation=45, ha='right')
        
        plt.tight_layout()
        plt.show()
    
    @staticmethod
    def plot_comparison(df: pd.DataFrame, symbol: str, 
                       columns: list = ['open', 'high', 'low', 'close']):
        """
        Plot multiple price metrics for comparison
        
        Args:
            df: DataFrame with stock data
            symbol: Stock ticker symbol
            columns: List of columns to plot
        """
        if df is None or df.empty:
            print("No data to plot")
            return
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        colors = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D']
        
        for i, col in enumerate(columns):
            if col in df.columns:
                ax.plot(df.index, df[col], linewidth=2, 
                       color=colors[i % len(colors)], 
                       label=col.capitalize(), alpha=0.8)
        
        ax.set_ylabel('Price ($)', fontsize=12, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12, fontweight='bold')
        ax.set_title(f'{symbol} Price Comparison', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.grid(True, alpha=0.3)
        ax.legend(loc='best')
        
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()
    
    @staticmethod
    def plot_moving_averages(df: pd.DataFrame, symbol: str, 
                            windows: list = [20, 50]):
        """
        Plot price with moving averages
        
        Args:
            df: DataFrame with stock data
            symbol: Stock ticker symbol
            windows: List of moving average window sizes
        """
        if df is None or df.empty:
            print("No data to plot")
            return
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Plot closing price
        ax.plot(df.index, df['close'], linewidth=2, 
               color='#2E86AB', label='Close Price', alpha=0.7)
        
        # Plot moving averages
        colors = ['#F18F01', '#C73E1D', '#6A994E']
        for i, window in enumerate(windows):
            ma = df['close'].rolling(window=window).mean()
            ax.plot(df.index, ma, linewidth=2, 
                   color=colors[i % len(colors)], 
                   label=f'{window}-Day MA', linestyle='--', alpha=0.8)
        
        ax.set_ylabel('Price ($)', fontsize=12, fontweight='bold')
        ax.set_xlabel('Date', fontsize=12, fontweight='bold')
        ax.set_title(f'{symbol} Price with Moving Averages', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.grid(True, alpha=0.3)
        ax.legend(loc='best')
        
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
    
    @staticmethod
    def plot_forecast(historical_df: pd.DataFrame, forecast_results: dict, symbol: str):
        """
        Plot historical data with forecast projections
        
        Args:
            historical_df: DataFrame with historical stock data
            forecast_results: Dictionary with forecast results
            symbol: Stock ticker symbol
        """
        if historical_df is None or historical_df.empty:
            print("No historical data to plot")
            return
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10),
                                        gridspec_kw={'height_ratios': [3, 1]})
        
        # Plot historical prices
        historical_dates = historical_df.index
        historical_prices = historical_df['close']
        
        ax1.plot(historical_dates, historical_prices, 
                linewidth=2, color='#2E86AB', label='Historical Price', alpha=0.8)
        
        # Plot forecast
        forecast_dates = forecast_results['forecast_dates']
        ensemble = forecast_results['ensemble']
        
        # Ensemble forecast line
        forecast_line = [historical_prices.iloc[-1]] + [ensemble['mean']] * len(forecast_dates)
        all_dates = [historical_dates[-1]] + list(forecast_dates)
        ax1.plot(all_dates, forecast_line, 
                linewidth=2, color='#F18F01', label='Ensemble Forecast', 
                linestyle='--', alpha=0.9)
        
        # Confidence interval
        lower_bound = [historical_prices.iloc[-1]] + [ensemble['low']] * len(forecast_dates)
        upper_bound = [historical_prices.iloc[-1]] + [ensemble['high']] * len(forecast_dates)
        ax1.fill_between(all_dates, lower_bound, upper_bound,
                         color='#F18F01', alpha=0.2, label='95% Confidence Interval')
        
        # Individual model forecasts
        stat_forecasts = forecast_results['statistical_forecasts']
        colors = ['#A23B72', '#6A994E', '#C73E1D']
        labels = ['ARIMA', 'Exp. Smoothing', 'Moving Avg']
        
        for i, (model_name, forecast) in enumerate(stat_forecasts.items()):
            if forecast is not None and len(forecast) > 0:
                model_line = [historical_prices.iloc[-1]] + list(forecast)
                ax1.plot(all_dates, model_line,
                        linewidth=1.5, color=colors[i % len(colors)],
                        label=labels[i], linestyle=':', alpha=0.6)
        
        # Claude AI forecast point
        claude = forecast_results['claude_analysis']
        if 'forecast_mid' in claude:
            try:
                claude_price = float(claude['forecast_mid'])
                ax1.scatter([forecast_dates[-1]], [claude_price],
                           s=200, color='#E63946', marker='*',
                           label='Claude AI Forecast', zorder=5, edgecolors='black')
            except (ValueError, TypeError):
                pass
        
        # Formatting
        ax1.set_ylabel('Price ($)', fontsize=12, fontweight='bold')
        ax1.set_title(f'{symbol} Stock Price Forecast - {forecast_results["forecast_horizon"]}',
                     fontsize=14, fontweight='bold', pad=20)
        ax1.grid(True, alpha=0.3)
        ax1.legend(loc='best', fontsize=9)
        
        # Add statistics box
        current_price = forecast_results['current_price']
        forecast_price = ensemble['mean']
        price_change = ((forecast_price - current_price) / current_price) * 100
        
        stats_text = (f"Current: ${current_price:.2f} | "
                     f"Forecast: ${forecast_price:.2f} | "
                     f"Change: {price_change:+.2f}%")
        ax1.text(0.02, 0.98, stats_text, transform=ax1.transAxes,
                fontsize=10, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.7))
        
        # Plot volume (historical only)
        ax2.bar(historical_dates, historical_df['volume'],
               color='#2E86AB', alpha=0.5, width=0.8, label='Historical Volume')
        ax2.set_ylabel('Volume', fontsize=12, fontweight='bold')
        ax2.set_xlabel('Date', fontsize=12, fontweight='bold')
        ax2.grid(True, alpha=0.3)
        ax2.legend(loc='upper left')
        
        # Format x-axis
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()
    
    @staticmethod
    def plot_forecast_comparison(forecast_results: dict, symbol: str):
        """
        Plot comparison of different forecasting methods
        
        Args:
            forecast_results: Dictionary with forecast results
            symbol: Stock ticker symbol
        """
        fig, ax = plt.subplots(figsize=(12, 7))
        
        current_price = forecast_results['current_price']
        ensemble = forecast_results['ensemble']
        stat_forecasts = forecast_results['statistical_forecasts']
        claude = forecast_results['claude_analysis']
        
        # Prepare data for plotting
        methods = ['Current\nPrice']
        values = [current_price]
        colors = ['#2E86AB']
        
        # Add statistical forecasts
        if stat_forecasts['arima'] is not None:
            methods.append('ARIMA')
            values.append(stat_forecasts['arima'].iloc[-1])
            colors.append('#A23B72')
        
        if stat_forecasts['exponential_smoothing'] is not None:
            methods.append('Exp.\nSmoothing')
            values.append(stat_forecasts['exponential_smoothing'].iloc[-1])
            colors.append('#6A994E')
        
        if stat_forecasts['moving_average'] is not None:
            methods.append('Moving\nAverage')
            values.append(stat_forecasts['moving_average'].iloc[-1])
            colors.append('#C73E1D')
        
        # Add ensemble
        methods.append('Ensemble\nMean')
        values.append(ensemble['mean'])
        colors.append('#F18F01')
        
        # Add Claude AI
        if 'forecast_mid' in claude:
            try:
                claude_price = float(claude['forecast_mid'])
                methods.append('Claude AI')
                values.append(claude_price)
                colors.append('#E63946')
            except (ValueError, TypeError):
                pass
        
        # Create bar chart
        bars = ax.bar(methods, values, color=colors, alpha=0.7, edgecolor='black', linewidth=1.5)
        
        # Add value labels on bars
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'${value:.2f}',
                   ha='center', va='bottom', fontweight='bold', fontsize=10)
        
        # Add horizontal line for current price
        ax.axhline(y=current_price, color='gray', linestyle='--', 
                  linewidth=2, alpha=0.5, label='Current Price')
        
        # Formatting
        ax.set_ylabel('Price ($)', fontsize=12, fontweight='bold')
        ax.set_title(f'{symbol} Forecast Comparison - {forecast_results["forecast_horizon"]}',
                    fontsize=14, fontweight='bold', pad=20)
        ax.grid(True, alpha=0.3, axis='y')
        ax.legend()
        
        plt.tight_layout()
        plt.show()
        plt.show()

# Made with Bob
