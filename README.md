# Bursa Malaysia Stock Analyzer

A simple Python tool to analyze Bursa Malaysia stocks using Yahoo Finance data.

## Features

- Fetches historical stock data from Yahoo Finance.
- Calculates Technical Indicators:
  - Simple Moving Average (SMA 20, 50)
  - Relative Strength Index (RSI 14)
- Provides a summary of the stock's trend and RSI status.

## Installation

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the script with a Bursa Malaysia stock ticker. You can use either the 4-digit code or the symbol ending with `.KL`.

### Examples:

- **Maybank (1155):**
  ```bash
  python bursa_analyzer.py 1155
  ```

- **Public Bank (1295):**
  ```bash
  python bursa_analyzer.py 1295.KL
  ```

- **Specify a different period (default is 1 year):**
  ```bash
  python bursa_analyzer.py 1155 --period 2y
  ```

## Output Explanation

- **Trend:**
  - **Strong Uptrend:** Price > SMA 20 > SMA 50.
  - **Short-term Uptrend:** Price > SMA 20.
  - **Strong Downtrend:** Price < SMA 20 < SMA 50.
  - **Short-term Downtrend:** Price < SMA 20.
- **RSI (Relative Strength Index):**
  - **Overbought (> 70):** Price might be overextended and could reverse.
  - **Oversold (< 30):** Price might be undervalued and could bounce.
