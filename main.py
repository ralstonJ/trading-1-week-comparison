#!/usr/bin/env python3
"""
Main orchestration script for 1-week candlestick comparison dashboard.
"""

import sys
from fetch_stock_data import fetch_all_data, load_companies_config
from analyze_candles import analyze_all_data, filter_bigger_candles, save_analysis_results
from generate_dashboard import generate_html_dashboard

def main():
    print("=" * 60)
    print("1-WEEK CANDLESTICK COMPARISON DASHBOARD")
    print("=" * 60)

    # Phase 1: Load configuration
    print("\n[1/5] Loading company configuration...")
    try:
        tickers = load_companies_config()
        ticker_preview = ', '.join(tickers[:5]) + ('...' if len(tickers) > 5 else '')
        print(f"  ✓ Loaded {len(tickers)} companies: {ticker_preview}")
    except FileNotFoundError as e:
        print(f"  ✗ Config file not found: {e}")
        return 1
    except Exception as e:
        print(f"  ✗ Error loading config: {e}")
        return 1

    # Phase 2: Fetch data
    print("\n[2/5] Fetching weekly stock data...")
    try:
        data_dict = fetch_all_data(tickers)
        print(f"  ✓ Successfully fetched data for {len(data_dict)} companies")
    except Exception as e:
        print(f"  ✗ Error fetching data: {e}")
        return 1

    if not data_dict:
        print("  ✗ No data fetched. Exiting.")
        return 1

    # Phase 3: Analyze candlesticks
    print("\n[3/5] Analyzing candlestick metrics...")
    try:
        analysis_results = analyze_all_data(data_dict)
        print(f"  ✓ Analyzed {len(analysis_results)} companies")

        # Show detailed metrics for each company
        for ticker, metrics in analysis_results.items():
            print(f"\n  {ticker}:")
            print(f"    Week 1:  Open=${metrics['week1_open']:.2f}, Close=${metrics['week1_close']:.2f}, Range=${metrics['week1_range']:.2f}")
            print(f"    Week 2:  Open=${metrics['week2_open']:.2f}, Close=${metrics['week2_close']:.2f}, Range=${metrics['week2_range']:.2f}")
            print(f"    Week 3:  Open=${metrics['week3_open']:.2f}, Close=${metrics['week3_close']:.2f}, Range=${metrics['week3_range']:.2f}")
            print(f"    Trend: {metrics['trend'].upper()}")
            print(f"    Bullish: {'YES ✓' if metrics['is_bigger'] else 'NO'}")
            print(f"    Criteria Met: {', '.join(metrics['criteria_met']) if metrics['criteria_met'] else 'None'}")
            print(f"    3-Week Change: {metrics['price_change_pct']:+.2f}%")

    except Exception as e:
        print(f"  ✗ Error analyzing data: {e}")
        return 1

    # Phase 4: Filter to bullish trends
    print("\n[4/5] Filtering to companies with bullish trends...")
    try:
        filtered_results = filter_bigger_candles(analysis_results)
        print(f"  ✓ Found {len(filtered_results)} companies with bullish trends")
        if filtered_results:
            print(f"    Companies: {', '.join(filtered_results.keys())}")
        save_analysis_results(analysis_results)
        print(f"  ✓ Saved analysis results to data/analysis_results.json")
    except Exception as e:
        print(f"  ✗ Error filtering results: {e}")
        return 1

    # Phase 5: Generate dashboard
    print("\n[5/5] Generating interactive dashboard...")
    try:
        # Pass ALL analysis results to dashboard (can toggle between bullish-only and all)
        generate_html_dashboard(data_dict, analysis_results)
        print(f"  ✓ Dashboard generated with {len(analysis_results)} companies")
    except Exception as e:
        print(f"  ✗ Error generating dashboard: {e}")
        return 1

    print("\n" + "=" * 60)
    print("✓ DASHBOARD GENERATION COMPLETE")
    print("=" * 60)
    print("\nOpen 'dashboard.html' in your browser to view the results.")
    print("=" * 60 + "\n")

    return 0

if __name__ == '__main__':
    sys.exit(main())
