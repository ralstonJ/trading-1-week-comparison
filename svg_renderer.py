import json

def create_candlestick_svg(metrics, week1_date, week2_date, week3_date):
    """Create SVG candlestick visualization for 3 weeks with accurate axis alignment.

    SVG Coordinate System (critical for understanding):
    - Origin (0,0) is at TOP-LEFT
    - X increases rightward (time)
    - Y increases DOWNWARD (inverted from normal math)

    Price Mapping (INVERTED):
    - Higher price value → lower Y coordinate (displayed higher on screen)
    - Formula: y = chart_bottom - ((price - chart_min) / chart_range) * chart_height
    - This inversion is why the SVG looks correct despite upside-down axes
    """
    week1_open = metrics['week1_open']
    week1_close = metrics['week1_close']
    week1_high = metrics['week1_high']
    week1_low = metrics['week1_low']

    week2_open = metrics['week2_open']
    week2_close = metrics['week2_close']
    week2_high = metrics['week2_high']
    week2_low = metrics['week2_low']

    week3_open = metrics['week3_open']
    week3_close = metrics['week3_close']
    week3_high = metrics['week3_high']
    week3_low = metrics['week3_low']

    all_prices = [week1_open, week1_close, week1_high, week1_low, week2_open, week2_close, week2_high, week2_low, week3_open, week3_close, week3_high, week3_low]
    min_price = min(all_prices)
    max_price = max(all_prices)
    price_range = max_price - min_price

    if price_range == 0:
        price_range = 1

    padding = price_range * 0.05
    chart_min = min_price - padding
    chart_max = max_price + padding
    chart_range = chart_max - chart_min

    svg_width = 420
    svg_height = 280
    chart_top = 15
    chart_bottom = 240
    chart_height = chart_bottom - chart_top
    left_margin = 50
    right_margin = 30
    chart_width = svg_width - left_margin - right_margin

    candle1_x = left_margin + (chart_width * 0.33)
    candle2_x = left_margin + (chart_width * 0.50)
    candle3_x = left_margin + (chart_width * 0.67)

    def price_to_y(price):
        return chart_bottom - ((price - chart_min) / chart_range) * chart_height

    def create_candle(x, open_p, close_p, high_p, low_p, date_label):
        is_bullish = close_p >= open_p
        color = '#2e7d32' if is_bullish else '#c62828'

        y_high = price_to_y(high_p)
        y_low = price_to_y(low_p)
        y_open = price_to_y(open_p)
        y_close = price_to_y(close_p)
        y_body_top = price_to_y(max(open_p, close_p))
        y_body_bottom = price_to_y(min(open_p, close_p))

        candle = f'<line x1="{x}" y1="{y_high}" x2="{x}" y2="{y_low}" stroke="{color}" stroke-width="1.5"/>'

        body_h = abs(y_close - y_open)
        if body_h < 3:
            body_h = 3

        candle += f'<rect x="{x-8}" y="{y_body_top}" width="16" height="{body_h}" fill="{color}" stroke="{color}" stroke-width="1"/>'
        candle += f'<text x="{x}" y="{chart_bottom + 20}" text-anchor="middle" font-size="11" font-weight="600" fill="#333">{date_label}</text>'

        return candle

    grid_lines = ""
    num_grid_lines = 5
    for i in range(num_grid_lines):
        price = chart_min + (chart_range / (num_grid_lines - 1)) * i
        y = price_to_y(price)
        grid_lines += f'<line x1="{left_margin}" y1="{y}" x2="{svg_width - right_margin}" y2="{y}" stroke="#e8e8e8" stroke-width="1"/>'
        grid_lines += f'<text x="55" y="{y + 4}" text-anchor="end" font-size="9" fill="#666">${price:.0f}</text>'

    svg = f'''<svg width="{svg_width}" height="{svg_height}" style="border: 1px solid #ddd; border-radius: 6px; background: white;">
        {grid_lines}
        <line x1="{left_margin}" y1="{chart_top}" x2="{left_margin}" y2="{chart_bottom}" stroke="#333" stroke-width="2"/>
        <line x1="{left_margin}" y1="{chart_bottom}" x2="{svg_width - right_margin}" y2="{chart_bottom}" stroke="#333" stroke-width="2"/>
        {create_candle(candle1_x, week1_open, week1_close, week1_high, week1_low, week1_date.split("-")[-1])}
        {create_candle(candle2_x, week2_open, week2_close, week2_high, week2_low, week2_date.split("-")[-1])}
        {create_candle(candle3_x, week3_open, week3_close, week3_high, week3_low, week3_date.split("-")[-1])}
        <g>
            <circle cx="320" cy="15" r="3" fill="#2e7d32"/>
            <text x="328" y="19" font-size="11" fill="#333">Bullish</text>
            <circle cx="320" cy="35" r="3" fill="#c62828"/>
            <text x="328" y="39" font-size="11" fill="#333">Bearish</text>
        </g>
    </svg>'''

    return svg
