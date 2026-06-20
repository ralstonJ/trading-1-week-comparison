import pandas as pd
import json
from pathlib import Path

def calculate_metrics_3week(week1, week2, week3):
    """Calculate candlestick metrics comparing three weeks.

    Bullish Criteria (is_bigger = True when):
    1. Uptrend: Close prices increasing (Week3 > Week2 > Week1)
    2. Increasing Volatility: Price range expanding (Week3 > Week2 > Week1)
    3. Bullish Current: Week 3 close >= open
    """
    week1_range = week1['High'] - week1['Low']
    week2_range = week2['High'] - week2['Low']
    week3_range = week3['High'] - week3['Low']

    week1_body = abs(week1['Close'] - week1['Open'])
    week2_body = abs(week2['Close'] - week2['Open'])
    week3_body = abs(week3['Close'] - week3['Open'])

    criteria_met = []
    trend = None
    is_bigger = False

    # Trend analysis
    is_uptrend = (week3['Close'] > week2['Close'] > week1['Close'])
    is_downtrend = (week3['Close'] < week2['Close'] < week1['Close'])
    is_range_increasing = (week3_range > week2_range > week1_range)
    is_bullish_current = week3['Close'] >= week3['Open']

    if is_uptrend:
        trend = 'uptrend'
        criteria_met.append('uptrend')
        is_bigger = True
    elif is_downtrend:
        trend = 'downtrend'
        criteria_met.append('downtrend')
    else:
        trend = 'sideways'

    if is_range_increasing:
        criteria_met.append('increasing_volatility')
        if is_uptrend:
            is_bigger = True

    if is_bullish_current:
        criteria_met.append('bullish_current')
        if is_uptrend:
            is_bigger = True

    price_change_pct = ((week3['Close'] - week1['Close']) / week1['Close'] * 100)

    # Week-to-week change (previous week to current week)
    week_to_week_change_pct = ((week3['Close'] - week2['Close']) / week2['Close'] * 100)

    # Check for Week 2 bearish + Week 3 bullish pattern
    week2_bearish = week2['Close'] < week2['Open']
    week3_bullish = week3['Close'] >= week3['Open']
    matches_pattern = week2_bearish and week3_bullish

    return {
        'week1_open': float(week1['Open']),
        'week1_close': float(week1['Close']),
        'week1_high': float(week1['High']),
        'week1_low': float(week1['Low']),
        'week1_range': float(week1_range),
        'week2_open': float(week2['Open']),
        'week2_close': float(week2['Close']),
        'week2_high': float(week2['High']),
        'week2_low': float(week2['Low']),
        'week2_range': float(week2_range),
        'week3_open': float(week3['Open']),
        'week3_close': float(week3['Close']),
        'week3_high': float(week3['High']),
        'week3_low': float(week3['Low']),
        'week3_range': float(week3_range),
        'trend': trend,
        'is_bigger': is_bigger,
        'criteria_met': criteria_met,
        'price_change_pct': float(price_change_pct),
        'week_to_week_change_pct': float(week_to_week_change_pct),
        'week2_bearish_week3_bullish': bool(matches_pattern),
    }

def analyze_all_data(data_dict):
    """Analyze candlestick data for all companies (3-week comparison)."""
    results = {}

    for ticker, data in data_dict.items():
        try:
            if len(data) < 3:
                print(f"  ✗ {ticker}: Need 3 weeks of data, got {len(data)}")
                continue

            week1 = data.iloc[-3]
            week2 = data.iloc[-2]
            week3 = data.iloc[-1]
            metrics = calculate_metrics_3week(week1, week2, week3)
            results[ticker] = metrics
        except Exception as e:
            print(f"  ✗ Analysis failed for {ticker}: {e}")
            continue

    return results

def filter_bigger_candles(analysis_results):
    """Filter to only companies with bigger candles."""
    return {
        ticker: metrics for ticker, metrics in analysis_results.items()
        if metrics['is_bigger']
    }

def save_analysis_results(results, output_path='data/analysis_results.json'):
    """Save analysis results to JSON file."""
    try:
        Path('data').mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w') as f:
            json.dump(results, f, indent=2)
        return output_path
    except Exception as e:
        print(f"  ✗ Error saving analysis results: {e}")
        raise

if __name__ == '__main__':
    print("Run via main.py for full workflow")
