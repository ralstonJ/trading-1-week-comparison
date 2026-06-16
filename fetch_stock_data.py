import yfinance as yf
import pandas as pd
import json
from pathlib import Path

def fetch_weekly_data(ticker, months_back=1):
    """Fetch last month of weekly data for a ticker."""
    try:
        data = yf.download(ticker, period=f'{months_back}mo', interval='1wk', progress=False)

        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        return data.dropna()
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return None

def save_raw_data(data, ticker, output_dir='data/raw'):
    """Save weekly data to CSV file."""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    filepath = f'{output_dir}/{ticker}_weekly.csv'
    data.to_csv(filepath)
    return filepath

def load_companies_config(config_path='config/companies.json'):
    """Load company list from config file."""
    with open(config_path, 'r') as f:
        config = json.load(f)
    return config['tickers']

def fetch_all_data(tickers):
    """Fetch and save data for all tickers."""
    results = {}
    for ticker in tickers:
        print(f"Fetching data for {ticker}...")
        data = fetch_weekly_data(ticker)
        if data is not None and len(data) >= 2:
            save_raw_data(data, ticker)
            results[ticker] = data
        else:
            print(f"  ⚠ Insufficient data for {ticker}")
    return results

if __name__ == '__main__':
    tickers = load_companies_config()
    all_data = fetch_all_data(tickers)
    print(f"\n✓ Fetched data for {len(all_data)}/{len(tickers)} companies")
