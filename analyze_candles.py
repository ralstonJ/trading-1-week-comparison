import pandas as pd
import json
from pathlib import Path

def calculate_metrics(old_week, new_week):
    """Calculate candlestick metrics comparing two weeks."""
    old_range = old_week['High'] - old_week['Low']
    new_range = new_week['High'] - new_week['Low']
    old_body = abs(old_week['Close'] - old_week['Open'])
    new_body = abs(new_week['Close'] - new_week['Open'])

    criteria_met = []
    is_bigger = False

    if new_range > old_range:
        criteria_met.append('larger_range')
        is_bigger = True

    if new_week['Close'] >= new_week['Open'] and new_week['Close'] > old_week['Close']:
        criteria_met.append('bullish_momentum')
        is_bigger = True

    if new_body > old_body:
        criteria_met.append('stronger_movement')
        is_bigger = True

    price_change_pct = ((new_week['Close'] - old_week['Close']) / old_week['Close'] * 100)

    return {
        'old_open': float(old_week['Open']),
        'old_close': float(old_week['Close']),
        'old_high': float(old_week['High']),
        'old_low': float(old_week['Low']),
        'old_range': float(old_range),
        'new_open': float(new_week['Open']),
        'new_close': float(new_week['Close']),
        'new_high': float(new_week['High']),
        'new_low': float(new_week['Low']),
        'new_range': float(new_range),
        'is_bigger': is_bigger,
        'criteria_met': criteria_met,
        'price_change_pct': float(price_change_pct),
    }

def analyze_all_data(data_dict):
    """Analyze candlestick data for all companies."""
    results = {}

    for ticker, data in data_dict.items():
        if len(data) >= 2:
            old_week = data.iloc[-2]
            new_week = data.iloc[-1]
            metrics = calculate_metrics(old_week, new_week)
            results[ticker] = metrics

    return results

def filter_bigger_candles(analysis_results):
    """Filter to only companies with bigger candles."""
    return {
        ticker: metrics for ticker, metrics in analysis_results.items()
        if metrics['is_bigger']
    }

def save_analysis_results(results, output_path='data/analysis_results.json'):
    """Save analysis results to JSON file."""
    Path('data').mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)
    return output_path

if __name__ == '__main__':
    print("Run via main.py for full workflow")
