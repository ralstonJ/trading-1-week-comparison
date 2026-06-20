import json

def generate_html_dashboard(json_data, output_file='dashboard.html'):
    """Generate HTML dashboard with embedded data and JavaScript."""
    data_json_str = json.dumps(json_data)

    html_content = """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>1-Week Candlestick Comparison Dashboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
        }

        .header {
            background: rgba(255, 255, 255, 0.95);
            color: #333;
            padding: 40px;
            border-radius: 12px;
            margin-bottom: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        }

        .header h1 {
            font-size: 32px;
            margin-bottom: 10px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }

        .header p {
            color: #666;
            font-size: 16px;
        }

        .view-toggle {
            display: flex;
            gap: 10px;
        }

        .toggle-btn, .filter-btn {
            padding: 10px 20px;
            border: 2px solid #667eea;
            background: white;
            color: #667eea;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
            font-size: 14px;
            transition: all 0.3s;
        }

        .filter-btn {
            padding: 10px 15px;
            border-color: #999;
            color: #666;
            font-size: 13px;
            margin-left: 8px;
        }

        .toggle-btn:hover, .filter-btn:hover {
            background: #667eea;
            color: white;
        }

        .toggle-btn.active, .filter-btn.active {
            background: #667eea;
            color: white;
            border-color: #667eea;
        }

        .view-container {
            display: none;
        }

        .view-container.active {
            display: block;
        }

        .cards-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .card {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 12px;
            padding: 25px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s, box-shadow 0.3s;
        }

        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
        }

        .card.hidden {
            display: none;
        }

        .card.pattern-match {
            border: 3px solid #667eea;
            box-shadow: 0 0 10px rgba(102, 126, 234, 0.3);
        }

        .card h3 {
            font-size: 24px;
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #667eea;
        }

        .trend-badge {
            margin-left: 10px;
            padding: 4px 10px;
            border-radius: 6px;
            font-size: 12px;
            font-weight: 600;
        }

        .trend-uptrend {
            background: #e8f5e9;
            color: #2e7d32;
        }

        .trend-downtrend {
            background: #ffebee;
            color: #c62828;
        }

        .trend-sideways {
            background: #f5f5f5;
            color: #666;
        }

        .chart-wrapper {
            background: white;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
            display: flex;
            justify-content: center;
            border: 1px solid #e0e0e0;
        }

        .chart-wrapper svg {
            max-width: 100%;
            height: auto;
        }

        .accordion {
            margin-bottom: 15px;
        }

        .accordion-btn {
            width: 100%;
            padding: 12px;
            background: #f0f2f7;
            border: 1px solid #e0e0e0;
            border-radius: 6px;
            color: #333;
            font-weight: 600;
            font-size: 13px;
            cursor: pointer;
            transition: all 0.3s;
            text-align: left;
        }

        .accordion-btn:hover {
            background: #667eea;
            color: white;
            border-color: #667eea;
        }

        .accordion-btn.active {
            background: #667eea;
            color: white;
            border-color: #667eea;
        }

        .accordion-content {
            max-height: 0;
            overflow: hidden;
            transition: max-height 0.3s ease;
        }

        .accordion-content.active {
            max-height: 500px;
        }

        .ohlc-details {
            display: grid;
            grid-template-columns: 1fr 1fr 1fr;
            gap: 12px;
            padding: 12px;
            background: #f8f9fa;
            border-radius: 0 0 6px 6px;
            border: 1px solid #e0e0e0;
            border-top: none;
        }

        @media (max-width: 1200px) {
            .ohlc-details {
                grid-template-columns: 1fr;
            }
        }

        .week-detail {
            font-size: 12px;
        }

        .week-detail strong {
            display: block;
            margin-bottom: 6px;
            color: #333;
        }

        .ohlc-row {
            color: #666;
            padding: 3px 0;
            font-family: 'Monaco', 'Menlo', monospace;
        }

        .criteria {
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
        }

        .badge {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }

        .loading {
            text-align: center;
            padding: 40px;
            color: white;
            font-size: 18px;
        }

        @media (max-width: 768px) {
            .header h1 {
                font-size: 24px;
            }

            .cards-grid {
                grid-template-columns: 1fr;
            }

            .view-toggle {
                flex-wrap: wrap;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 20px;">
                <div>
                    <h1>📊 3-Week Candlestick Trend Analysis</h1>
                    <p>Companies with Bullish Trends · 3-Week Comparison</p>
                </div>
                <div class="view-toggle">
                    <button class="filter-btn active" onclick="filterCompanies('all')">📊 All Companies</button>
                    <button class="filter-btn" onclick="filterCompanies('pattern')">↗️ W2 Bearish → W3 Bullish</button>
                </div>
            </div>
        </div>

        <div id="cards-view" class="view-container active">
            <div id="cards-grid" class="cards-grid">
                <div class="loading">Loading data...</div>
            </div>
        </div>
    </div>

    <script>
        let allData = """ + data_json_str + """;
        let currentFilter = 'all';

        function renderCards() {
            const grid = document.getElementById('cards-grid');
            grid.innerHTML = '';

            Object.values(allData).forEach(company => {
                const card = createCard(company);
                grid.appendChild(card);
            });

            filterCompanies(currentFilter);
        }

        function createCard(company) {
            const card = document.createElement('div');
            card.className = `card ${company.is_bullish ? 'bullish-card' : 'non-bullish'} ${company.is_pattern_match ? 'pattern-match' : ''}`;
            card.dataset.ticker = company.ticker;
            card.dataset.bullish = company.is_bullish;
            card.dataset.pattern = company.is_pattern_match;

            const trendClass = `trend-${company.trend}`;

            card.innerHTML = `
                <h3>${company.ticker} <span class="trend-badge ${trendClass}">${company.trend.charAt(0).toUpperCase() + company.trend.slice(1)}</span></h3>
                <div class="accordion">
                    <button class="accordion-btn" onclick="toggleAccordion(this)">📈 Candlestick Chart (Click to expand)</button>
                    <div class="accordion-content">
                        <div class="chart-wrapper">${company.svg}</div>
                    </div>
                </div>
                <div class="accordion">
                    <button class="accordion-btn" onclick="toggleAccordion(this)">📊 Week Details (Click to expand)</button>
                    <div class="accordion-content">
                        <div class="ohlc-details">
                            <div class="week-detail">
                                <strong>Week 1 (${company.week1.date})</strong>
                                <div class="ohlc-row">O: $${company.week1.open} | H: $${company.week1.high}</div>
                                <div class="ohlc-row">L: $${company.week1.low} | C: $${company.week1.close}</div>
                            </div>
                            <div class="week-detail">
                                <strong>Week 2 (${company.week2.date})</strong>
                                <div class="ohlc-row">O: $${company.week2.open} | H: $${company.week2.high}</div>
                                <div class="ohlc-row">L: $${company.week2.low} | C: $${company.week2.close}</div>
                            </div>
                            <div class="week-detail">
                                <strong style="color: #2e7d32;">Week 3 (${company.week3.date})</strong>
                                <div class="ohlc-row">O: $${company.week3.open} | H: $${company.week3.high}</div>
                                <div class="ohlc-row">L: $${company.week3.low} | C: $${company.week3.close}</div>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="criteria">
                    ${company.criteria_met.map(c => `<span class="badge">${c.replace(/_/g, ' ').toUpperCase()}</span>`).join('')}
                </div>
            `;

            return card;
        }

        function toggleAccordion(btn) {
            const content = btn.nextElementSibling;
            btn.classList.toggle('active');
            content.classList.toggle('active');
        }

        function switchView(viewName) {
            document.querySelectorAll('.toggle-btn').forEach(btn => btn.classList.remove('active'));
            event.target.classList.add('active');
        }

        function filterCompanies(filterType) {
            currentFilter = filterType;
            document.querySelectorAll('.filter-btn').forEach(btn => btn.classList.remove('active'));
            event.target.classList.add('active');

            const cards = document.querySelectorAll('.card');
            cards.forEach(card => {
                card.classList.remove('hidden');

                if (filterType === 'all') {
                    card.style.display = 'block';
                } else if (filterType === 'bullish') {
                    card.style.display = card.dataset.bullish === 'true' ? 'block' : 'none';
                } else if (filterType === 'pattern') {
                    card.style.display = card.dataset.pattern === 'true' ? 'block' : 'none';
                }
            });
        }

        renderCards();
    </script>
</body>
</html>
"""

    try:
        with open(output_file, 'w') as f:
            f.write(html_content)
        print(f"✓ Dashboard template created: {output_file}")
    except Exception as e:
        print(f"  ✗ Error creating dashboard HTML: {e}")

    return output_file
