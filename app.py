from flask import Flask, render_template_string, send_file
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import io
import base64
import time_series_visualizer

app = Flask(__name__)

# Generate plots
def generate_plots():
    """Generate all plots and convert to base64 for display"""
    plots = {}
    
    # Generate line plot
    fig_line = time_series_visualizer.draw_line_plot()
    img_line = io.BytesIO()
    fig_line.savefig(img_line, format='png')
    img_line.seek(0)
    plots['line'] = base64.b64encode(img_line.getvalue()).decode()
    plt.close(fig_line)
    
    # Generate bar plot
    fig_bar = time_series_visualizer.draw_bar_plot()
    img_bar = io.BytesIO()
    fig_bar.savefig(img_bar, format='png')
    img_bar.seek(0)
    plots['bar'] = base64.b64encode(img_bar.getvalue()).decode()
    plt.close(fig_bar)
    
    # Generate box plot
    fig_box = time_series_visualizer.draw_box_plot()
    img_box = io.BytesIO()
    fig_box.savefig(img_box, format='png')
    img_box.seek(0)
    plots['box'] = base64.b64encode(img_box.getvalue()).decode()
    plt.close(fig_box)
    
    return plots

@app.route('/')
def index():
    plots = generate_plots()
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Page View Time Series Visualizer</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 20px;
                background-color: #f5f5f5;
            }}
            .container {{
                max-width: 1200px;
                margin: 0 auto;
                background-color: white;
                padding: 20px;
                border-radius: 8px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }}
            h1 {{
                color: #333;
                text-align: center;
            }}
            .plot-section {{
                margin: 30px 0;
                text-align: center;
            }}
            .plot-section h2 {{
                color: #666;
                border-bottom: 2px solid #007bff;
                padding-bottom: 10px;
            }}
            img {{
                max-width: 100%;
                height: auto;
                border: 1px solid #ddd;
                border-radius: 4px;
                margin-top: 10px;
            }}
            .info {{
                background-color: #e7f3ff;
                border-left: 4px solid #2196F3;
                padding: 12px;
                margin: 20px 0;
                border-radius: 4px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Page View Time Series Visualizer</h1>
            <p class="info">
                <strong>Data:</strong> freeCodeCamp Forum Page Views (May 2016 - December 2019)<br>
                <strong>Analysis:</strong> Visualizes daily page views with trend and seasonality analysis
            </p>
            
            <div class="plot-section">
                <h2>1. Daily freeCodeCamp Forum Page Views (5/2016-12/2019)</h2>
                <p>Line plot showing the trend of daily page views over time</p>
                <img src="data:image/png;base64,{plots['line']}" alt="Line Plot">
            </div>
            
            <div class="plot-section">
                <h2>2. Average Daily Page Views by Month and Year</h2>
                <p>Bar chart showing average page views for each month grouped by year</p>
                <img src="data:image/png;base64,{plots['bar']}" alt="Bar Plot">
            </div>
            
            <div class="plot-section">
                <h2>3. Year-wise and Month-wise Box Plots</h2>
                <p>Box plots showing distribution trends and seasonality patterns</p>
                <img src="data:image/png;base64,{plots['box']}" alt="Box Plot">
            </div>
            
            <div class="info" style="margin-top: 40px;">
                <strong>Project Summary:</strong><br>
                This project analyzes freeCodeCamp forum page view data using Pandas, Matplotlib, and Seaborn.
                The data has been cleaned by removing the top 2.5% and bottom 2.5% of values to eliminate outliers.
            </div>
        </div>
    </body>
    </html>
    """
    
    return render_template_string(html)

@app.route('/line')
def line_plot():
    return send_file('line_plot.png', mimetype='image/png')

@app.route('/bar')
def bar_plot():
    return send_file('bar_plot.png', mimetype='image/png')

@app.route('/box')
def box_plot():
    return send_file('box_plot.png', mimetype='image/png')

if __name__ == '__main__':
    print("Starting Flask server on http://localhost:5000")
    print("Open your browser and navigate to http://localhost:5000")
    app.run(debug=True, port=5000)
