import pandas as pd
import json
import os

# Define paths
workspace_dir = r'c:\Users\venuc\OneDrive\Desktop\nxt wave-week 4'
cleaned_csv_path = os.path.join(workspace_dir, 'zomato_cleaned.csv')
output_html_path = os.path.join(workspace_dir, 'dashboard.html')

# 1. Read cleaned data
df = pd.read_csv(cleaned_csv_path)

# Extract only columns needed for dashboard to keep file lightweight
dashboard_cols = [
    'Restaurant Name', 'City', 'Average Cost for two', 
    'Has Table booking', 'Has Online delivery', 
    'Aggregate rating', 'Votes', 'Cuisines'
]
df_dash = df[dashboard_cols].copy()

# Convert to JSON string
records_json = df_dash.to_json(orient='records')

# Define HTML layout with high-end glassmorphism styling
html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Zomato India Data Detective Analytics Dashboard</title>
    <meta name="description" content="Premium interactive analytics dashboard exploring Zomato India restaurant ratings, costs, online delivery, and table booking data.">
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <!-- FontAwesome Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- Chart.js CDN -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        :root {{
            --accent: #e23744;
            --accent-glow: rgba(226, 55, 68, 0.15);
            --accent-glow-strong: rgba(226, 55, 68, 0.4);
            --bg-dark: #090a0f;
            --bg-glass: rgba(255, 255, 255, 0.02);
            --border-glass: rgba(255, 255, 255, 0.05);
            --text-primary: #f3f4f6;
            --text-secondary: #9ca3af;
            --card-radius: 16px;
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            -webkit-font-smoothing: antialiased;
        }}

        body {{
            background: radial-gradient(circle at 10% 20%, #1e0b0e 0%, var(--bg-dark) 90%);
            color: var(--text-primary);
            font-family: 'Inter', sans-serif;
            min-height: 100vh;
            overflow-x: hidden;
            line-height: 1.5;
        }}

        .container {{
            max-width: 1400px;
            margin: 0 auto;
            padding: 32px 24px;
        }}

        /* Header section */
        header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 40px;
            border-bottom: 1px solid var(--border-glass);
            padding-bottom: 24px;
        }}

        .brand-section {{
            display: flex;
            align-items: center;
            gap: 16px;
        }}

        .brand-logo {{
            background: linear-gradient(135deg, var(--accent), #ff5a66);
            width: 48px;
            height: 48px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 4px 20px var(--accent-glow-strong);
            animation: pulse 2s infinite;
        }}

        .brand-logo i {{
            font-size: 1.5rem;
            color: white;
        }}

        h1 {{
            font-family: 'Outfit', sans-serif;
            font-size: 1.85rem;
            font-weight: 800;
            letter-spacing: -0.5px;
            background: linear-gradient(to right, #ffffff, #e5e7eb);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .subtitle {{
            font-size: 0.85rem;
            color: var(--text-secondary);
            font-weight: 500;
            letter-spacing: 1px;
            text-transform: uppercase;
        }}

        .badge-live {{
            background: rgba(16, 185, 129, 0.1);
            color: #10b981;
            border: 1px solid rgba(16, 185, 129, 0.2);
            padding: 6px 12px;
            border-radius: 100px;
            font-size: 0.75rem;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 6px;
        }}

        .badge-live::before {{
            content: '';
            display: inline-block;
            width: 8px;
            height: 8px;
            background-color: #10b981;
            border-radius: 50%;
            animation: pulse-green 1.5s infinite;
        }}

        /* Glassmorphism Card Utility */
        .glass-card {{
            background: var(--bg-glass);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--border-glass);
            border-radius: var(--card-radius);
            padding: 24px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1), border-color 0.3s, box-shadow 0.3s;
        }}

        .glass-card:hover {{
            transform: translateY(-4px);
            border-color: rgba(226, 55, 68, 0.3);
            box-shadow: 0 12px 40px 0 rgba(226, 55, 68, 0.08);
        }}

        /* KPI Dashboard Grid */
        .kpi-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }}

        .kpi-card {{
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            height: 140px;
        }}

        .kpi-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            color: var(--text-secondary);
            font-size: 0.85rem;
            font-weight: 600;
        }}

        .kpi-value {{
            font-family: 'Outfit', sans-serif;
            font-size: 2.2rem;
            font-weight: 700;
            margin-top: 10px;
            color: white;
        }}

        .kpi-footer {{
            font-size: 0.75rem;
            color: var(--text-secondary);
            margin-top: auto;
            display: flex;
            align-items: center;
            gap: 6px;
        }}

        .kpi-icon {{
            width: 40px;
            height: 40px;
            border-radius: 10px;
            background: rgba(255, 255, 255, 0.03);
            display: flex;
            align-items: center;
            justify-content: center;
            color: var(--accent);
            font-size: 1.15rem;
        }}

        /* Filters Section */
        .filter-section {{
            margin-bottom: 40px;
            display: flex;
            flex-direction: column;
            gap: 16px;
        }}

        .filter-bar {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 16px;
        }}

        .filter-group {{
            display: flex;
            flex-direction: column;
            gap: 8px;
        }}

        .filter-label {{
            font-size: 0.75rem;
            font-weight: 600;
            color: var(--text-secondary);
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .form-control {{
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid var(--border-glass);
            color: white;
            padding: 12px 16px;
            border-radius: 10px;
            font-family: inherit;
            font-size: 0.9rem;
            outline: none;
            transition: border-color 0.2s, background-color 0.2s;
            width: 100%;
        }}

        .form-control:focus {{
            border-color: var(--accent);
            background: rgba(255, 255, 255, 0.04);
        }}

        select.form-control {{
            cursor: pointer;
            appearance: none;
            background-image: url("data:image/svg+xml;utf8,<svg fill='white' height='24' viewBox='0 0 24 24' width='24' xmlns='http://www.w3.org/2000/svg'><path d='M7 10l5 5 5-5z'/><path d='M0 0h24v24H0z' fill='none'/></svg>");
            background-repeat: no-repeat;
            background-position: right 12px center;
            background-size: 20px;
            padding-right: 40px;
        }}

        /* Tooltip style */
        .tooltip {{
            position: relative;
            display: inline-block;
            cursor: help;
            margin-left: 6px;
            color: rgba(255, 255, 255, 0.3);
            font-size: 0.8rem;
        }}

        .tooltip .tooltiptext {{
            visibility: hidden;
            width: 240px;
            background-color: #12131a;
            color: #e5e7eb;
            text-align: center;
            border-radius: 8px;
            padding: 8px 12px;
            position: absolute;
            z-index: 10;
            bottom: 125%;
            left: 50%;
            transform: translateX(-50%);
            opacity: 0;
            transition: opacity 0.2s;
            font-size: 0.7rem;
            font-weight: normal;
            border: 1px solid var(--border-glass);
            box-shadow: 0 10px 25px rgba(0,0,0,0.5);
            pointer-events: none;
            line-height: 1.4;
        }}

        .tooltip:hover .tooltiptext {{
            visibility: visible;
            opacity: 1;
        }}

        /* Grid Charts */
        .charts-grid {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 24px;
            margin-bottom: 40px;
        }}

        @media (max-width: 968px) {{
            .charts-grid {{
                grid-template-columns: 1fr;
            }}
        }}

        .chart-card {{
            min-height: 380px;
            display: flex;
            flex-direction: column;
        }}

        .chart-title {{
            font-family: 'Outfit', sans-serif;
            font-size: 1.1rem;
            font-weight: 600;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}

        .chart-container {{
            position: relative;
            flex-grow: 1;
            height: 280px;
            width: 100%;
        }}

        /* One-sentence Insights panel */
        .insights-section {{
            margin-bottom: 40px;
        }}

        .insights-header {{
            font-family: 'Outfit', sans-serif;
            font-size: 1.25rem;
            font-weight: 700;
            margin-bottom: 16px;
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .insights-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 20px;
        }}

        .insight-card {{
            display: flex;
            align-items: flex-start;
            gap: 16px;
            padding: 20px;
            background: rgba(255,255,255,0.01);
            border-left: 4px solid var(--accent);
        }}

        .insight-number {{
            background: var(--accent-glow);
            color: var(--accent);
            width: 32px;
            height: 32px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            font-size: 0.9rem;
            flex-shrink: 0;
        }}

        .insight-text {{
            font-size: 0.9rem;
            font-weight: 500;
            color: var(--text-primary);
        }}

        /* Data table section */
        .data-section {{
            margin-bottom: 40px;
        }}

        .table-responsive {{
            width: 100%;
            overflow-x: auto;
            border-radius: 12px;
            border: 1px solid var(--border-glass);
            background: rgba(255, 255, 255, 0.01);
            margin-top: 16px;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            text-align: left;
            font-size: 0.85rem;
        }}

        th {{
            background: rgba(255, 255, 255, 0.02);
            color: var(--text-secondary);
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            padding: 16px 20px;
            border-bottom: 1px solid var(--border-glass);
            font-size: 0.75rem;
        }}

        td {{
            padding: 14px 20px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.02);
            color: var(--text-primary);
        }}

        tr:hover td {{
            background: rgba(255, 255, 255, 0.015);
            color: white;
        }}

        .badge {{
            padding: 4px 8px;
            border-radius: 6px;
            font-size: 0.7rem;
            font-weight: 600;
            display: inline-block;
        }}

        .badge-success {{
            background: rgba(16, 185, 129, 0.1);
            color: #10b981;
        }}

        .badge-danger {{
            background: rgba(239, 68, 68, 0.1);
            color: #ef4444;
        }}

        .rating-chip {{
            display: inline-flex;
            align-items: center;
            gap: 4px;
            font-weight: 700;
            padding: 4px 8px;
            border-radius: 6px;
            color: white;
            font-size: 0.75rem;
        }}

        /* Table Pagination styling */
        .pagination-container {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 16px 20px;
            border-top: 1px solid var(--border-glass);
            font-size: 0.8rem;
            color: var(--text-secondary);
        }}

        .pagination-buttons {{
            display: flex;
            gap: 8px;
        }}

        .btn {{
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid var(--border-glass);
            color: white;
            padding: 8px 16px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 0.8rem;
            font-weight: 500;
            transition: all 0.2s;
            outline: none;
        }}

        .btn:hover:not(:disabled) {{
            background: var(--accent);
            border-color: var(--accent);
            box-shadow: 0 4px 12px var(--accent-glow);
        }}

        .btn:disabled {{
            opacity: 0.3;
            cursor: not-allowed;
        }}

        /* Animations */
        @keyframes pulse {{
            0% {{ box-shadow: 0 0 0 0 rgba(226, 55, 68, 0.4); }}
            70% {{ box-shadow: 0 0 0 10px rgba(226, 55, 68, 0); }}
            100% {{ box-shadow: 0 0 0 0 rgba(226, 55, 68, 0); }}
        }}

        @keyframes pulse-green {{
            0% {{ transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); }}
            70% {{ transform: scale(1); box-shadow: 0 0 0 6px rgba(16, 185, 129, 0); }}
            100% {{ transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }}
        }}

        /* Footer */
        footer {{
            margin-top: 60px;
            text-align: center;
            font-size: 0.75rem;
            color: var(--text-secondary);
            border-top: 1px solid var(--border-glass);
            padding-top: 24px;
            padding-bottom: 24px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <header>
            <div class="brand-section">
                <div class="brand-logo">
                    <i class="fa-solid fa-utensils"></i>
                </div>
                <div>
                    <h1>Zomato India</h1>
                    <div class="subtitle">AI Data Detective • Analytics Dashboard</div>
                </div>
            </div>
            <div class="badge-live">
                Live Data Sandbox
            </div>
        </header>

        <!-- KPI Grid -->
        <div class="kpi-grid">
            <div class="glass-card kpi-card">
                <div class="kpi-header">
                    <span>TOTAL RESTAURANTS</span>
                    <div class="kpi-icon"><i class="fa-solid fa-store"></i></div>
                </div>
                <div class="kpi-value" id="kpi-total-restaurants">0</div>
                <div class="kpi-footer">
                    <i class="fa-solid fa-circle-check" style="color: #10b981;"></i>
                    <span>All matching records loaded</span>
                    <div class="tooltip"><i class="fa-solid fa-circle-info"></i>
                        <span class="tooltiptext">Total counts of restaurants matching your active search filters.</span>
                    </div>
                </div>
            </div>

            <div class="glass-card kpi-card">
                <div class="kpi-header">
                    <span>AVERAGE RATING</span>
                    <div class="kpi-icon"><i class="fa-solid fa-star"></i></div>
                </div>
                <div class="kpi-value" id="kpi-avg-rating">0.00</div>
                <div class="kpi-footer">
                    <i class="fa-solid fa-star-half-stroke" style="color: #fbbf24;"></i>
                    <span>Scale 0.0 to 5.0</span>
                    <div class="tooltip"><i class="fa-solid fa-circle-info"></i>
                        <span class="tooltiptext">The arithmetic mean of active restaurant aggregate scores.</span>
                    </div>
                </div>
            </div>

            <div class="glass-card kpi-card">
                <div class="kpi-header">
                    <span>AVG COST FOR TWO</span>
                    <div class="kpi-icon"><i class="fa-solid fa-indian-rupee-sign"></i></div>
                </div>
                <div class="kpi-value" id="kpi-avg-cost">₹0</div>
                <div class="kpi-footer">
                    <i class="fa-solid fa-arrow-trend-up" style="color: var(--accent);"></i>
                    <span>Standard dining cost</span>
                    <div class="tooltip"><i class="fa-solid fa-circle-info"></i>
                        <span class="tooltiptext">The mean estimated cost for a meal of two people in INR.</span>
                    </div>
                </div>
            </div>

            <div class="glass-card kpi-card">
                <div class="kpi-header">
                    <span>ONLINE DELIVERY %</span>
                    <div class="kpi-icon"><i class="fa-solid fa-truck-ramp-box"></i></div>
                </div>
                <div class="kpi-value" id="kpi-delivery-pct">0.0%</div>
                <div class="kpi-footer">
                    <i class="fa-solid fa-mobile-screen-button" style="color: #60a5fa;"></i>
                    <span>App-enabled ordering</span>
                    <div class="tooltip"><i class="fa-solid fa-circle-info"></i>
                        <span class="tooltiptext">Percentage of active restaurants offering online ordering on Zomato.</span>
                    </div>
                </div>
            </div>
        </div>

        <!-- Filters Section -->
        <div class="glass-card filter-section">
            <h2 class="filter-label" style="font-family: 'Outfit'; font-size: 0.9rem; color: white;">Interactive Filters</h2>
            <div class="filter-bar">
                <div class="filter-group">
                    <span class="filter-label">Search Restaurant</span>
                    <input type="text" id="search-input" class="form-control" placeholder="Search by name or cuisines...">
                </div>
                <div class="filter-group">
                    <span class="filter-label">City</span>
                    <select id="city-filter" class="form-control">
                        <option value="ALL">All Cities</option>
                    </select>
                </div>
                <div class="filter-group">
                    <span class="filter-label">Online Delivery</span>
                    <select id="delivery-filter" class="form-control">
                        <option value="ALL">All</option>
                        <option value="YES">Yes (Online)</option>
                        <option value="NO">No (Offline Only)</option>
                    </select>
                </div>
                <div class="filter-group">
                    <span class="filter-label">Table Booking</span>
                    <select id="booking-filter" class="form-control">
                        <option value="ALL">All</option>
                        <option value="YES">Yes</option>
                        <option value="NO">No</option>
                    </select>
                </div>
            </div>
        </div>

        <!-- Charts Grid -->
        <div class="charts-grid">
            <div class="glass-card chart-card">
                <h3 class="chart-title">
                    <span>Online Delivery vs. Average Rating</span>
                    <div class="tooltip"><i class="fa-solid fa-circle-info"></i>
                        <span class="tooltiptext">Compares average ratings of restaurants with vs. without online delivery.</span>
                    </div>
                </h3>
                <div class="chart-container">
                    <canvas id="ratingDeliveryChart"></canvas>
                </div>
            </div>

            <div class="glass-card chart-card">
                <h3 class="chart-title">
                    <span>Average Cost for Two (Top 10 Cities)</span>
                    <div class="tooltip"><i class="fa-solid fa-circle-info"></i>
                        <span class="tooltiptext">Compiles average meals cost for two people in key Indian metro cities.</span>
                    </div>
                </h3>
                <div class="chart-container">
                    <canvas id="costCityChart"></canvas>
                </div>
            </div>

            <div class="glass-card chart-card">
                <h3 class="chart-title">
                    <span>Rating Score Distribution</span>
                    <div class="tooltip"><i class="fa-solid fa-circle-info"></i>
                        <span class="tooltiptext">Breakdown of restaurant listings by quality classification.</span>
                    </div>
                </h3>
                <div class="chart-container">
                    <canvas id="ratingDistributionChart"></canvas>
                </div>
            </div>

            <div class="glass-card chart-card">
                <h3 class="chart-title">
                    <span>Customer Votes vs. Rating Score</span>
                    <div class="tooltip"><i class="fa-solid fa-circle-info"></i>
                        <span class="tooltiptext">Visualizes voter volume distribution across different rating scores.</span>
                    </div>
                </h3>
                <div class="chart-container">
                    <canvas id="votesRatingChart"></canvas>
                </div>
            </div>
        </div>

        <!-- Insights -->
        <div class="insights-section">
            <h2 class="insights-header">
                <i class="fa-solid fa-lightbulb" style="color: #fbbf24;"></i>
                <span>AI Data Detective Insights</span>
            </h2>
            <div class="insights-grid">
                <div class="glass-card insight-card">
                    <div class="insight-number">1</div>
                    <div class="insight-text">Offering online delivery is linked to a 0.98-point average rating increase (3.24 vs 2.26) and nearly doubles customer vote counts.</div>
                </div>
                <div class="glass-card insight-card">
                    <div class="insight-number">2</div>
                    <div class="insight-text">Table booking remains highly exclusive, available in only 13.1% of restaurants, and is strongly correlated with premium pricing.</div>
                </div>
                <div class="glass-card insight-card">
                    <div class="insight-number">3</div>
                    <div class="insight-text">New Delhi, Noida, and Gurgaon represent the highest density of restaurants, accounting for over 80% of total listings.</div>
                </div>
            </div>
        </div>

        <!-- Restaurant Data Table -->
        <div class="glass-card data-section">
            <h3 class="chart-title" style="margin-bottom: 10px;">
                <span>Detailed Restaurant Listings</span>
                <div class="tooltip"><i class="fa-solid fa-circle-info"></i>
                    <span class="tooltiptext">Displays the paginated, raw list of Zomato restaurants matching filters.</span>
                </div>
            </h3>
            <div class="table-responsive">
                <table>
                    <thead>
                        <tr>
                            <th>Restaurant Name</th>
                            <th>City</th>
                            <th>Cuisines</th>
                            <th>Avg Cost (2)</th>
                            <th>Rating</th>
                            <th>Online Delivery</th>
                            <th>Table Booking</th>
                        </tr>
                    </thead>
                    <tbody id="restaurant-table-body">
                        <!-- Filled by JS -->
                    </tbody>
                </table>
                <div class="pagination-container">
                    <span id="table-info-text">Showing 0 to 0 of 0 entries</span>
                    <div class="pagination-buttons">
                        <button class="btn" id="prev-page-btn" disabled>Previous</button>
                        <button class="btn" id="next-page-btn" disabled>Next</button>
                    </div>
                </div>
            </div>
        </div>

        <!-- Footer -->
        <footer>
            <p>Zomato India Data Detective Assignment • Built with vanilla CSS & Chart.js</p>
        </footer>
    </div>

    <!-- Embedded Data & Controller -->
    <script>
        // Inline dataset generated dynamically by build script
        const rawData = {records_json};

        // UI States
        let filteredData = [...rawData];
        let currentPage = 1;
        const rowsPerPage = 10;

        // Chart instances
        let ratingDeliveryChart = null;
        let costCityChart = null;
        let ratingDistributionChart = null;
        let votesRatingChart = null;

        // DOM elements
        const searchInput = document.getElementById('search-input');
        const cityFilter = document.getElementById('city-filter');
        const deliveryFilter = document.getElementById('delivery-filter');
        const bookingFilter = document.getElementById('booking-filter');
        
        const kpiTotal = document.getElementById('kpi-total-restaurants');
        const kpiRating = document.getElementById('kpi-avg-rating');
        const kpiCost = document.getElementById('kpi-avg-cost');
        const kpiDelivery = document.getElementById('kpi-delivery-pct');

        const tableBody = document.getElementById('restaurant-table-body');
        const prevPageBtn = document.getElementById('prev-page-btn');
        const nextPageBtn = document.getElementById('next-page-btn');
        const tableInfoText = document.getElementById('table-info-text');

        // Setup filter values
        function setupFilters() {{
            const cities = [...new Set(rawData.map(r => r.City))].sort();
            cities.forEach(city => {{
                const opt = document.createElement('option');
                opt.value = city;
                opt.textContent = city;
                cityFilter.appendChild(opt);
            }});
        }}

        // Calculate and Update KPIs
        function updateKPIs() {{
            const count = filteredData.length;
            kpiTotal.textContent = count.toLocaleString('en-IN');

            if (count > 0) {{
                const avgRating = filteredData.reduce((sum, r) => sum + r['Aggregate rating'], 0) / count;
                kpiRating.textContent = avgRating.toFixed(2);

                const avgCost = filteredData.reduce((sum, r) => sum + r['Average Cost for two'], 0) / count;
                kpiCost.textContent = `₹${{Math.round(avgCost).toLocaleString('en-IN')}}`;

                const deliveryPct = (filteredData.filter(r => r['Has Online delivery'] === 1).length / count) * 100;
                kpiDelivery.textContent = `${{deliveryPct.toFixed(1)}}%`;
            }} else {{
                kpiRating.textContent = "0.00";
                kpiCost.textContent = "₹0";
                kpiDelivery.textContent = "0.0%";
            }}
        }}

        // Format Cuisines to make them short
        function formatCuisines(c) {{
            if (!c) return 'Other';
            if (c.length > 30) {{
                return c.substring(0, 27) + '...';
            }}
            return c;
        }}

        // Get Rating Color Class for style
        function getRatingColor(r) {{
            if (r >= 4.0) return '#10b981'; // Green
            if (r >= 3.0) return '#34d399'; // Light Green
            if (r >= 2.0) return '#fbbf24'; // Yellow
            if (r > 0) return '#f59e0b';    // Orange
            return '#6b7280';               // Grey
        }}

        // Update Table Page
        function renderTable() {{
            const total = filteredData.length;
            const totalPages = Math.ceil(total / rowsPerPage);
            
            if (currentPage < 1) currentPage = 1;
            if (currentPage > totalPages && totalPages > 0) currentPage = totalPages;

            prevPageBtn.disabled = currentPage === 1 || total === 0;
            nextPageBtn.disabled = currentPage === totalPages || total === 0;

            const startIdx = (currentPage - 1) * rowsPerPage;
            const endIdx = Math.min(startIdx + rowsPerPage, total);

            tableInfoText.textContent = total > 0 
                ? `Showing ${{startIdx + 1}} to ${{endIdx}} of ${{total.toLocaleString('en-IN')}} entries`
                : "Showing 0 to 0 of 0 entries";

            tableBody.innerHTML = '';
            
            if (total === 0) {{
                tableBody.innerHTML = `<tr><td colspan="7" style="text-align: center; color: var(--text-secondary); padding: 30px;">No matching restaurants found matching the selected filters.</td></tr>`;
                return;
            }}

            const pageData = filteredData.slice(startIdx, endIdx);
            pageData.forEach(row => {{
                const tr = document.createElement('tr');
                
                const onlineDelText = row['Has Online delivery'] === 1 ? 'Yes' : 'No';
                const onlineDelClass = row['Has Online delivery'] === 1 ? 'badge-success' : 'badge-danger';

                const tableBookText = row['Has Table booking'] === 1 ? 'Yes' : 'No';
                const tableBookClass = row['Has Table booking'] === 1 ? 'badge-success' : 'badge-danger';

                const ratingColor = getRatingColor(row['Aggregate rating']);

                tr.innerHTML = `
                    <td style="font-weight: 600; color: white;">${{row['Restaurant Name']}}</td>
                    <td>${{row['City']}}</td>
                    <td title="${{row['Cuisines']}}">${{formatCuisines(row['Cuisines'])}}</td>
                    <td style="font-weight: 500;">₹${{row['Average Cost for two'].toLocaleString('en-IN')}}</td>
                    <td><span class="rating-chip" style="background-color: ${{ratingColor}}">${{row['Aggregate rating'].toFixed(1)}}</span></td>
                    <td><span class="badge ${{onlineDelClass}}">${{onlineDelText}}</span></td>
                    <td><span class="badge ${{tableBookClass}}">${{tableBookText}}</span></td>
                `;
                tableBody.appendChild(tr);
            }});
        }}

        // Setup Charts
        function initCharts() {{
            Chart.defaults.color = '#9ca3af';
            Chart.defaults.font.family = "'Inter', sans-serif";

            // Chart 1: Delivery vs Rating Bar Chart
            const ctx1 = document.getElementById('ratingDeliveryChart').getContext('2d');
            ratingDeliveryChart = new Chart(ctx1, {{
                type: 'bar',
                data: {{
                    labels: ['No Online Delivery', 'Online Delivery Available'],
                    datasets: [{{
                        label: 'Average Rating',
                        data: [0, 0],
                        backgroundColor: ['#6b7280', '#e23744'],
                        borderWidth: 0,
                        borderRadius: 8,
                        barThickness: 50
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {{
                        legend: {{ display: false }}
                    }},
                    scales: {{
                        y: {{
                            min: 0,
                            max: 5,
                            grid: {{ color: 'rgba(255,255,255,0.05)' }}
                        }},
                        x: {{ grid: {{ display: false }} }}
                    }}
                }}
            }});

            // Chart 2: Top Cities Cost Horizontal Bar Chart
            const ctx2 = document.getElementById('costCityChart').getContext('2d');
            costCityChart = new Chart(ctx2, {{
                type: 'bar',
                data: {{
                    labels: [],
                    datasets: [{{
                        label: 'Avg Cost for Two (₹)',
                        data: [],
                        backgroundColor: 'rgba(226, 55, 68, 0.7)',
                        borderColor: '#e23744',
                        borderWidth: 1,
                        borderRadius: 6
                    }}]
                }},
                options: {{
                    indexAxis: 'y',
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {{
                        legend: {{ display: false }}
                    }},
                    scales: {{
                        x: {{ grid: {{ color: 'rgba(255,255,255,0.05)' }} }},
                        y: {{ grid: {{ display: false }} }}
                    }}
                }}
            }});

            // Chart 3: Rating Score Distribution Doughnut Chart
            const ctx3 = document.getElementById('ratingDistributionChart').getContext('2d');
            ratingDistributionChart = new Chart(ctx3, {{
                type: 'doughnut',
                data: {{
                    labels: ['Excellent (4.5+)', 'Very Good (4.0-4.4)', 'Good (3.5-3.9)', 'Average (2.5-3.4)', 'Poor (<2.5)', 'Not Rated'],
                    datasets: [{{
                        data: [0, 0, 0, 0, 0, 0],
                        backgroundColor: ['#10b981', '#34d399', '#fbbf24', '#f59e0b', '#ef4444', '#4b5563'],
                        borderWidth: 0
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {{
                        legend: {{
                            position: 'right',
                            labels: {{
                                font: {{ size: 10 }},
                                padding: 15
                            }}
                        }}
                    }},
                    cutout: '65%'
                }}
            }});

            // Chart 4: Votes vs Rating Scatter Chart
            const ctx4 = document.getElementById('votesRatingChart').getContext('2d');
            votesRatingChart = new Chart(ctx4, {{
                type: 'scatter',
                data: {{
                    datasets: [{{
                        label: 'Restaurants',
                        data: [],
                        backgroundColor: 'rgba(226, 55, 68, 0.3)',
                        pointRadius: 4,
                        hoverPointRadius: 6
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {{
                        legend: {{ display: false }}
                    }},
                    scales: {{
                        x: {{
                            title: {{ display: true, text: 'Rating Score (0-5)' }},
                            min: 0,
                            max: 5,
                            grid: {{ color: 'rgba(255,255,255,0.05)' }}
                        }},
                        y: {{
                            title: {{ display: true, text: 'Number of Votes' }},
                            grid: {{ color: 'rgba(255,255,255,0.05)' }}
                        }}
                    }}
                }}
            }});
        }}

        // Update Charts Data based on Filtered Dataset
        function updateCharts() {{
            // 1. Delivery vs Rating Data Update
            const withDel = filteredData.filter(r => r['Has Online delivery'] === 1);
            const withoutDel = filteredData.filter(r => r['Has Online delivery'] === 0);
            
            const avgWithDel = withDel.length > 0 ? (withDel.reduce((s, r) => s + r['Aggregate rating'], 0) / withDel.length).toFixed(2) : 0;
            const avgWithoutDel = withoutDel.length > 0 ? (withoutDel.reduce((s, r) => s + r['Aggregate rating'], 0) / withoutDel.length).toFixed(2) : 0;

            ratingDeliveryChart.data.datasets[0].data = [avgWithoutDel, avgWithDel];
            ratingDeliveryChart.update();

            // 2. Average Cost by City (Top 10 Cities by count in active selection)
            const cityMap = {{}};
            filteredData.forEach(r => {{
                if (!cityMap[r.City]) {{
                    cityMap[r.City] = {{ totalCost: 0, count: 0 }};
                }}
                cityMap[r.City].totalCost += r['Average Cost for two'];
                cityMap[r.City].count++;
            }});

            const citiesData = Object.keys(cityMap).map(city => ({{
                city: city,
                count: cityMap[city].count,
                avgCost: Math.round(cityMap[city].totalCost / cityMap[city].count)
            }})).sort((a, b) => b.count - a.count).slice(0, 10); // top 10

            costCityChart.data.labels = citiesData.map(c => c.city);
            costCityChart.data.datasets[0].data = citiesData.map(c => c.avgCost);
            costCityChart.update();

            // 3. Rating Distribution
            let excellent = 0, verygood = 0, good = 0, average = 0, poor = 0, notrated = 0;
            filteredData.forEach(r => {{
                const rating = r['Aggregate rating'];
                if (rating === 0) notrated++;
                else if (rating >= 4.5) excellent++;
                else if (rating >= 4.0) verygood++;
                else if (rating >= 3.5) good++;
                else if (rating >= 2.5) average++;
                else poor++;
            }});

            ratingDistributionChart.data.datasets[0].data = [excellent, verygood, good, average, poor, notrated];
            ratingDistributionChart.update();

            // 4. Votes vs Rating Scatter Data (Subsampled to max 800 points for chart performance)
            let scatterPoints = filteredData.map(r => ({{ x: r['Aggregate rating'], y: r.Votes }}));
            if (scatterPoints.length > 800) {{
                // Quick random subsampling
                scatterPoints = scatterPoints.sort(() => 0.5 - Math.random()).slice(0, 800);
            }}

            votesRatingChart.data.datasets[0].data = scatterPoints;
            votesRatingChart.update();
        }}

        // Run filtering
        function filterData() {{
            const searchVal = searchInput.value.toLowerCase().trim();
            const cityVal = cityFilter.value;
            const deliveryVal = deliveryFilter.value;
            const bookingVal = bookingFilter.value;

            filteredData = rawData.filter(r => {{
                // Search filter
                const matchesSearch = !searchVal || 
                    r['Restaurant Name'].toLowerCase().includes(searchVal) || 
                    r['Cuisines'].toLowerCase().includes(searchVal);

                // City filter
                const matchesCity = cityVal === 'ALL' || r.City === cityVal;

                // Online Delivery filter
                const matchesDelivery = deliveryVal === 'ALL' || 
                    (deliveryVal === 'YES' && r['Has Online delivery'] === 1) || 
                    (deliveryVal === 'NO' && r['Has Online delivery'] === 0);

                // Table Booking filter
                const matchesBooking = bookingVal === 'ALL' || 
                    (bookingVal === 'YES' && r['Has Table booking'] === 1) || 
                    (bookingVal === 'NO' && r['Has Table booking'] === 0);

                return matchesSearch && matchesCity && matchesDelivery && matchesBooking;
            }});

            currentPage = 1;
            updateKPIs();
            renderTable();
            updateCharts();
        }}

        // Event Listeners
        searchInput.addEventListener('input', filterData);
        cityFilter.addEventListener('change', filterData);
        deliveryFilter.addEventListener('change', filterData);
        bookingFilter.addEventListener('change', filterData);

        prevPageBtn.addEventListener('click', () => {{
            currentPage--;
            renderTable();
        }});

        nextPageBtn.addEventListener('click', () => {{
            currentPage++;
            renderTable();
        }});

        // Initialize App
        window.addEventListener('DOMContentLoaded', () => {{
            setupFilters();
            updateKPIs();
            initCharts();
            updateCharts();
            renderTable();
        }});
    </script>
</body>
</html>
"""

# 2. Write the HTML file to the workspace
with open(output_html_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Interactive dashboard successfully generated and saved to: {output_html_path}")
