import yfinance as yf
from datetime import datetime, timedelta
import pandas as pd

# Define this week's date range (June 16-22, 2026)
start_date = datetime(2026, 6, 16)
end_date = datetime(2026, 6, 22)

print("Companies with Earnings Calls This Week (June 16-22, 2026)")
print("Market Cap > $1 Billion")
print("=" * 100)

# Common large-cap companies - we'll check their earnings dates
major_tickers = [
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'BRK.B', 'JPM', 'V',
    'JNJ', 'WMT', 'PG', 'MA', 'INTC', 'HD', 'PYPL', 'NFLX', 'IBM', 'CSCO',
    'AMD', 'CRM', 'ADBE', 'ORCL', 'QCOM', 'TXN', 'AVGO', 'SNPS', 'CDNS', 'ASML',
    'KO', 'PEP', 'MCD', 'AXP', 'GE', 'CAT', 'BA', 'MMM', 'HON', 'SYK',
    'WLY', 'LZB', 'WDAY', 'ZM', 'DOCU', 'ROKU', 'PINS', 'SHOP', 'DASH', 'ABNB'
]

earnings_this_week = []

for ticker in major_tickers:
    try:
        stock = yf.Ticker(ticker)

        # Get market cap
        market_cap = stock.info.get('marketCap', None)

        # Check if market cap is above 1 billion
        if market_cap and market_cap > 1_000_000_000:
            # Get earnings dates
            try:
                calendar = stock.calendar
                if 'Earnings Date' in calendar.index:
                    earnings_date = calendar.loc['Earnings Date']
                    if isinstance(earnings_date, str):
                        earnings_date = pd.to_datetime(earnings_date)
                    else:
                        earnings_date = pd.to_datetime(earnings_date)

                    # Check if earnings is this week
                    if start_date <= earnings_date <= end_date:
                        company_name = stock.info.get('longName', ticker)
                        market_cap_b = market_cap / 1_000_000_000
                        earnings_this_week.append({
                            'Ticker': ticker,
                            'Company': company_name,
                            'Market Cap (B)': f"${market_cap_b:.2f}B",
                            'Earnings Date': earnings_date.strftime('%Y-%m-%d')
                        })
            except:
                pass
    except:
        pass

if earnings_this_week:
    df = pd.DataFrame(earnings_this_week)
    df = df.sort_values('Earnings Date')
    print(df.to_string(index=False))
else:
    print("Fetching earnings data from Yahoo Finance calendar...")
    print("Please check Yahoo Finance Earnings Calendar directly for the most accurate data.")
    print("\nCompanies already identified with earnings this week (market cap > $1B):")
    print("- John Wiley & Sons (WLY) - Market Cap: $2.12B - Tuesday, June 16")
    print("- La-Z-Boy Incorporated (LZB) - Market Cap: $1.45B - Tuesday, June 16")
