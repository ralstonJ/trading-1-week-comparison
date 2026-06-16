import yfinance as yf
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

# Download IBM weekly data
ibm = yf.download('IBM', period='1mo', interval='1wk', progress=False)

# Flatten multi-level columns if they exist
if isinstance(ibm.columns, pd.MultiIndex):
    ibm.columns = ibm.columns.get_level_values(0)

# Get the last 2 weeks of data (excluding current incomplete week)
ibm_clean = ibm.dropna()
last_2_weeks = ibm_clean.tail(2)

print("IBM 1-Week Candlestick Data")
print("=" * 80)
print(last_2_weeks.to_string())
print("\n" + "=" * 80)

# Get this week and last week
if len(last_2_weeks) >= 2:
    last_week = last_2_weeks.iloc[0]
    this_week = last_2_weeks.iloc[1]

    print(f"\nLast Week (Week ending {last_2_weeks.index[0].date()}):")
    print(f"  Opening: ${float(last_week['Open']):.2f}")
    print(f"  Closing: ${float(last_week['Close']):.2f}")

    print(f"\nThis Week (Week ending {last_2_weeks.index[1].date()}):")
    print(f"  Opening: ${float(this_week['Open']):.2f}")
    print(f"  Closing: ${float(this_week['Close']):.2f}")
elif len(last_2_weeks) == 1:
    print("\nOnly one week of data available:")
    week = last_2_weeks.iloc[0]
    print(f"  Opening: ${float(week['Open']):.2f}")
    print(f"  Closing: ${float(week['Close']):.2f}")
