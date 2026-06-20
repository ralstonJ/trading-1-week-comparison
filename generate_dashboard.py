import json
from data_serializer import generate_json_data
from html_template import generate_html_dashboard as generate_html

def generate_html_dashboard(data_dict, analysis_results, output_file='dashboard.html'):
    """Orchestrate dashboard generation: serialize data → generate HTML.

    This is the thin orchestration layer that coordinates the modular components:
    1. svg_renderer.py - SVG candlestick generation
    2. data_serializer.py - JSON data formatting
    3. html_template.py - HTML/CSS/JS generation
    """
    try:
        # Step 1: Generate JSON with SVG data
        json_file = generate_json_data(data_dict, analysis_results)

        # Step 2: Load JSON data
        with open(json_file, 'r') as f:
            json_data = json.load(f)

        # Step 3: Generate HTML dashboard with embedded data
        generate_html(json_data, output_file)

    except Exception as e:
        print(f"  ✗ Dashboard generation failed: {e}")
        raise

if __name__ == '__main__':
    print("Run via main.py for full workflow")
