import argparse
import yfinance as yf
import pandas as pd
import sys

def calculate_indicators(data):
    """Calculate basic technical indicators."""
    # Simple Moving Averages
    data['SMA20'] = data['Close'].rolling(window=20).mean()
    data['SMA50'] = data['Close'].rolling(window=50).mean()

    # RSI
    delta = data['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    data['RSI'] = 100 - (100 / (1 + rs))

    return data

def fetch_data(ticker_symbol, period='1y'):
    """Fetch stock data from Yahoo Finance."""
    # Bursa Malaysia stocks usually end with .KL in Yahoo Finance
    # If the user provides just the 4-digit code, append .KL
    if not ticker_symbol.endswith('.KL') and (len(ticker_symbol) == 4 and ticker_symbol.isdigit()):
        ticker_symbol += '.KL'

    print(f"Fetching data for {ticker_symbol}...")
    try:
        ticker = yf.Ticker(ticker_symbol)
        data = ticker.history(period=period)
        if data.empty:
            print(f"No data found for {ticker_symbol}. Please check the ticker symbol.")
            return None
        return data
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

def analyze_stock(data, ticker_symbol):
    """Analyze stock data and print a summary."""
    latest = data.iloc[-1]
    prev = data.iloc[-2]

    current_price = latest['Close']
    change = current_price - prev['Close']
    pct_change = (change / prev['Close']) * 100

    print(f"\n--- Analysis for {ticker_symbol} ---")
    print(f"Current Price: RM {current_price:.2f} ({change:+.2f}, {pct_change:+.2f}%)")

    # Trend Analysis
    if current_price > latest['SMA20'] > latest['SMA50']:
        trend = "Strong Uptrend"
    elif current_price > latest['SMA20']:
        trend = "Short-term Uptrend"
    elif current_price < latest['SMA20'] < latest['SMA50']:
        trend = "Strong Downtrend"
    elif current_price < latest['SMA20']:
        trend = "Short-term Downtrend"
    else:
        trend = "Neutral / Consolidating"

    print(f"Trend: {trend}")

    # RSI Analysis
    rsi = latest['RSI']
    rsi_status = "Neutral"
    if rsi > 70:
        rsi_status = "Overbought (Potential Reversal)"
    elif rsi < 30:
        rsi_status = "Oversold (Potential Bounce)"

    print(f"RSI (14): {rsi:.2f} - {rsi_status}")

    # SMA Details
    print(f"SMA 20: {latest['SMA20']:.2f}")
    print(f"SMA 50: {latest['SMA50']:.2f}")

def main():
    parser = argparse.ArgumentParser(description='Bursa Malaysia Stock Market Analyzer')
    parser.add_argument('ticker', help='Stock ticker symbol (e.g., 1155.KL or 1155)')
    parser.add_argument('--period', default='1y', help='Data period (e.g., 1mo, 3mo, 6mo, 1y, 2y, 5y, max)')

    args = parser.parse_args()

    data = fetch_data(args.ticker, args.period)
    if data is not None:
        data = calculate_indicators(data)
        if len(data) < 50:
            print("Warning: Not enough data for some indicators (needs at least 50 days for SMA50).")
        analyze_stock(data, args.ticker)

if __name__ == "__main__":
    main()
