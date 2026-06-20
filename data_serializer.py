import json
from pathlib import Path
from svg_renderer import create_candlestick_svg

def generate_json_data(data_dict, analysis_results, output_file='data.json'):
    """Generate JSON file with all analysis results and SVG data."""
    Path('data').mkdir(parents=True, exist_ok=True)

    data = {}

    for ticker in sorted(analysis_results.keys()):
        if ticker in data_dict:
            try:
                metrics = analysis_results[ticker]
                df = data_dict[ticker]

                week1_friday = df.index[-3]
                week2_friday = df.index[-2]
                week3_friday = df.index[-1]

                week1_date_raw = week1_friday.strftime('%Y-%m-%d')
                week2_date_raw = week2_friday.strftime('%Y-%m-%d')
                week3_date_raw = week3_friday.strftime('%Y-%m-%d')

                week1_date = week1_friday.strftime('%b %d')
                week2_date = week2_friday.strftime('%b %d')
                week3_date = week3_friday.strftime('%b %d')

                svg = create_candlestick_svg(metrics, week1_date_raw, week2_date_raw, week3_date_raw)

                data[ticker] = {
                    'ticker': ticker,
                    'trend': metrics['trend'],
                    'is_bullish': bool(metrics['is_bigger']),
                    'is_pattern_match': bool(metrics.get('week2_bearish_week3_bullish', False)),
                    'criteria_met': metrics['criteria_met'],
                    'week1': {
                        'date': week1_date,
                        'open': round(metrics['week1_open'], 2),
                        'close': round(metrics['week1_close'], 2),
                        'high': round(metrics['week1_high'], 2),
                        'low': round(metrics['week1_low'], 2),
                    },
                    'week2': {
                        'date': week2_date,
                        'open': round(metrics['week2_open'], 2),
                        'close': round(metrics['week2_close'], 2),
                        'high': round(metrics['week2_high'], 2),
                        'low': round(metrics['week2_low'], 2),
                    },
                    'week3': {
                        'date': week3_date,
                        'open': round(metrics['week3_open'], 2),
                        'close': round(metrics['week3_close'], 2),
                        'high': round(metrics['week3_high'], 2),
                        'low': round(metrics['week3_low'], 2),
                    },
                    'price_change_pct': round(metrics['price_change_pct'], 2),
                    'week_to_week_change_pct': round(metrics['week_to_week_change_pct'], 2),
                    'svg': svg,
                }
            except Exception as e:
                print(f"  ✗ Error serializing {ticker}: {e}")
                continue

    with open(output_file, 'w') as f:
        json.dump(data, f)

    print(f"✓ Data file created: {output_file}")
    return output_file
