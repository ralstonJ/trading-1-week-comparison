import pandas as pd
import json

def create_candlestick_svg(metrics, old_date, new_date):
    """Create SVG candlestick visualization."""
    old_open = metrics['old_open']
    old_close = metrics['old_close']
    old_high = metrics['old_high']
    old_low = metrics['old_low']

    new_open = metrics['new_open']
    new_close = metrics['new_close']
    new_high = metrics['new_high']
    new_low = metrics['new_low']

    # Find range for scaling
    all_prices = [old_open, old_close, old_high, old_low, new_open, new_close, new_high, new_low]
    min_price = min(all_prices)
    max_price = max(all_prices)
    price_range = max_price - min_price

    if price_range == 0:
        price_range = 1

    # SVG dimensions
    svg_width = 300
    svg_height = 200
    chart_height = 140
    chart_y_start = 20
    padding = 30

    # Scaling function
    def price_to_y(price):
        return svg_height - 30 - ((price - min_price) / price_range) * chart_height

    # Create candlesticks
    def create_candle(x, open_p, close_p, high_p, low_p, date_label):
        is_bullish = close_p >= open_p
        color = '#2e7d32' if is_bullish else '#c62828'

        body_top = min(open_p, close_p)
        body_bottom = max(open_p, close_p)
        body_height = max(abs(close_p - open_p), 2)

        y_high = price_to_y(high_p)
        y_low = price_to_y(low_p)
        y_open = price_to_y(open_p)
        y_close = price_to_y(close_p)
        y_body_top = price_to_y(body_top)

        # Wick (thin line from high to low)
        candle = f'<line x1="{x}" y1="{y_high}" x2="{x}" y2="{y_low}" stroke="{color}" stroke-width="1"/>'

        # Body (rectangle from open to close)
        body_y = y_body_top
        body_h = abs(y_close - y_open)
        if body_h < 2:
            body_h = 2

        candle += f'<rect x="{x-6}" y="{body_y}" width="12" height="{body_h}" fill="{color}" stroke="{color}" stroke-width="1"/>'

        # Date label
        candle += f'<text x="{x}" y="{svg_height-5}" text-anchor="middle" font-size="11" fill="#666">{date_label}</text>'

        return candle

    # Create SVG
    svg = f'''<svg width="{svg_width}" height="{svg_height}" style="border: 1px solid #e0e0e0; border-radius: 4px; background: white;">
        <!-- Grid lines -->
        <line x1="40" y1="20" x2="40" y2="{svg_height-30}" stroke="#e0e0e0" stroke-width="1"/>
        <line x1="40" y1="{svg_height-30}" x2="{svg_width-10}" y2="{svg_height-30}" stroke="#e0e0e0" stroke-width="1"/>

        <!-- Price labels -->
        <text x="35" y="25" text-anchor="end" font-size="10" fill="#999">${max_price:.0f}</text>
        <text x="35" y="{svg_height-25}" text-anchor="end" font-size="10" fill="#999">${min_price:.0f}</text>

        <!-- Candlesticks -->
        {create_candle(100, old_open, old_close, old_high, old_low, old_date.split("-")[-1])}
        {create_candle(200, new_open, new_close, new_high, new_low, new_date.split("-")[-1])}

        <!-- Legend -->
        <circle cx="50" cy="10" r="3" fill="#2e7d32"/>
        <text x="58" y="14" font-size="10" fill="#666">Bullish</text>

        <circle cx="130" cy="10" r="3" fill="#c62828"/>
        <text x="138" y="14" font-size="10" fill="#666">Bearish</text>
    </svg>'''

    return svg

def create_metrics_table(analysis_results):
    """Create a summary table of metrics for qualifying companies."""
    rows = []
    for ticker, metrics in analysis_results.items():
        rows.append({
            'Ticker': ticker,
            'Last Week Open': f"${metrics['old_open']:.2f}",
            'Last Week Close': f"${metrics['old_close']:.2f}",
            'This Week Open': f"${metrics['new_open']:.2f}",
            'This Week Close': f"${metrics['new_close']:.2f}",
            'Price Change %': f"{metrics['price_change_pct']:.2f}%",
            'Criteria Met': ', '.join(metrics['criteria_met'])
        })

    df = pd.DataFrame(rows)
    return df

def generate_html_dashboard(data_dict, analysis_results, output_file='dashboard.html'):
    """Generate complete HTML dashboard without external charting libraries."""
    metrics_df = create_metrics_table(analysis_results)

    # Build candlestick comparison cards
    candlestick_cards = ""
    for ticker in sorted(analysis_results.keys()):
        if ticker in data_dict:
            metrics = analysis_results[ticker]
            data = data_dict[ticker]

            old_date_raw = data.index[-2].strftime('%Y-%m-%d')
            new_date_raw = data.index[-1].strftime('%Y-%m-%d')
            old_date = data.index[-2].strftime('%B %d')
            new_date = data.index[-1].strftime('%B %d')

            svg = create_candlestick_svg(metrics, old_date_raw, new_date_raw)
            criteria_badges = "".join([f'<span class="badge">{c.replace("_", " ").title()}</span>' for c in metrics['criteria_met']])

            candlestick_cards += f"""
            <div class="card">
                <h3>{ticker}</h3>
                <div class="chart-wrapper">
                    {svg}
                </div>
                <div class="ohlc-details">
                    <div class="week-detail">
                        <strong>Week ending {old_date}</strong>
                        <div class="ohlc-row">O: ${metrics['old_open']:.2f} | H: ${metrics['old_high']:.2f}</div>
                        <div class="ohlc-row">L: ${metrics['old_low']:.2f} | C: ${metrics['old_close']:.2f}</div>
                    </div>
                    <div class="week-detail">
                        <strong style="color: #2e7d32;">Week ending {new_date}</strong>
                        <div class="ohlc-row">O: ${metrics['new_open']:.2f} | H: ${metrics['new_high']:.2f}</div>
                        <div class="ohlc-row">L: ${metrics['new_low']:.2f} | C: ${metrics['new_close']:.2f}</div>
                    </div>
                </div>
                <div class="metrics">
                    <div class="metric-row">
                        <span class="label">Last Week Range:</span>
                        <span class="value">${metrics['old_range']:.2f}</span>
                    </div>
                    <div class="metric-row">
                        <span class="label">This Week Range:</span>
                        <span class="value highlight">${metrics['new_range']:.2f}</span>
                    </div>
                    <div class="metric-row">
                        <span class="label">Price Change:</span>
                        <span class="value {'positive' if metrics['price_change_pct'] >= 0 else 'negative'}">{metrics['price_change_pct']:+.2f}%</span>
                    </div>
                </div>
                <div class="criteria">
                    {criteria_badges}
                </div>
            </div>
            """

    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>1-Week Candlestick Comparison Dashboard</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}

        .header {{
            background: rgba(255, 255, 255, 0.95);
            color: #333;
            padding: 40px;
            border-radius: 12px;
            margin-bottom: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        }}

        .header h1 {{
            font-size: 32px;
            margin-bottom: 10px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}

        .header p {{
            color: #666;
            font-size: 16px;
        }}

        .view-toggle {{
            display: flex;
            gap: 10px;
        }}

        .toggle-btn {{
            padding: 10px 20px;
            border: 2px solid #667eea;
            background: white;
            color: #667eea;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
            font-size: 14px;
            transition: all 0.3s;
        }}

        .toggle-btn:hover {{
            background: #667eea;
            color: white;
        }}

        .toggle-btn.active {{
            background: #667eea;
            color: white;
        }}

        .view-container {{
            display: none;
        }}

        .view-container.active {{
            display: block;
        }}

        .cards-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}

        .table-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}

        #table-view .card {{
            padding: 20px;
        }}

        #table-view .metrics {{
            display: none;
        }}

        #table-view .ohlc-details {{
            display: none;
        }}

        #table-view .criteria {{
            display: none;
        }}

        .card {{
            background: rgba(255, 255, 255, 0.95);
            border-radius: 12px;
            padding: 25px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s, box-shadow 0.3s;
        }}

        .card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
        }}

        .card h3 {{
            font-size: 24px;
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #667eea;
        }}

        .chart-wrapper {{
            background: white;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
            display: flex;
            justify-content: center;
            border: 1px solid #e0e0e0;
        }}

        .ohlc-details {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
            margin-bottom: 15px;
            padding: 12px;
            background: #f8f9fa;
            border-radius: 6px;
        }}

        .week-detail {{
            font-size: 12px;
        }}

        .week-detail strong {{
            display: block;
            margin-bottom: 6px;
            color: #333;
        }}

        .ohlc-row {{
            color: #666;
            padding: 3px 0;
            font-family: 'Monaco', 'Menlo', monospace;
        }}

        .metrics {{
            margin-bottom: 20px;
        }}

        .metric-row {{
            display: flex;
            justify-content: space-between;
            padding: 10px 0;
            border-bottom: 1px solid #eee;
        }}

        .metric-row:last-child {{
            border-bottom: none;
        }}

        .label {{
            color: #666;
            font-size: 14px;
        }}

        .value {{
            font-weight: bold;
            color: #333;
            font-family: 'Monaco', 'Menlo', monospace;
        }}

        .value.highlight {{
            color: #667eea;
        }}

        .value.positive {{
            color: #2e7d32;
        }}

        .value.negative {{
            color: #c62828;
        }}

        .criteria {{
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
        }}

        .badge {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }}

        .table-section {{
            background: rgba(255, 255, 255, 0.95);
            padding: 30px;
            border-radius: 12px;
            margin-bottom: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        }}

        .table-section h2 {{
            color: #333;
            margin-bottom: 20px;
            font-size: 22px;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
        }}

        th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: 600;
            font-size: 14px;
        }}

        td {{
            padding: 12px 15px;
            border-bottom: 1px solid #eee;
            font-size: 14px;
        }}

        tr:hover {{
            background: #f8f9fa;
        }}

.no-data {{
            background: rgba(255, 255, 255, 0.95);
            padding: 40px;
            border-radius: 12px;
            text-align: center;
            color: #666;
            font-size: 18px;
        }}

        @media (max-width: 768px) {{
            .header h1 {{
                font-size: 24px;
            }}

            .cards-grid {{
                grid-template-columns: 1fr;
            }}

            table {{
                font-size: 12px;
            }}

            th, td {{
                padding: 8px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h1>📊 1-Week Candlestick Comparison Dashboard</h1>
                    <p>Companies with "Bigger Candles" · Week Comparison (June 8 vs June 15, 2026)</p>
                </div>
                <div class="view-toggle">
                    <button class="toggle-btn active" onclick="switchView('cards')">📇 Card View</button>
                    <button class="toggle-btn" onclick="switchView('table')">📋 Table View</button>
                </div>
            </div>
        </div>


        <div id="cards-view" class="view-container active">
            {'<div class="cards-grid">' + candlestick_cards + '</div>' if analysis_results else '<div class="no-data">No companies meet the "bigger candle" criteria this week</div>'}
        </div>

        <div id="table-view" class="view-container">
            {'<div class="table-grid">' + candlestick_cards + '</div>' if analysis_results else '<div class="no-data">No companies meet the "bigger candle" criteria this week</div>'}
        </div>

    </div>

    <script>
        function switchView(viewName) {{
            // Hide all views
            document.getElementById('cards-view').classList.remove('active');
            document.getElementById('table-view').classList.remove('active');

            // Remove active class from all buttons
            document.querySelectorAll('.toggle-btn').forEach(btn => {{
                btn.classList.remove('active');
            }});

            // Show selected view
            document.getElementById(viewName + '-view').classList.add('active');

            // Mark button as active
            event.target.classList.add('active');
        }}
    </script>
</body>
</html>
"""

    with open(output_file, 'w') as f:
        f.write(html_content)

    print(f"✓ Dashboard created: {output_file}")
    return output_file

if __name__ == '__main__':
    print("Run via main.py for full workflow")
