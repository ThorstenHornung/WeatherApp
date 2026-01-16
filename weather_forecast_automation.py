#!/usr/bin/env python3
"""
Automated Weather Forecast Report Generator
Fetches weather data, generates HTML report, and uploads to cloud storage
"""

import requests
import pandas as pd
from datetime import datetime, timedelta
import math
import json
import os
import sys
import argparse
from pathlib import Path

# Fix Windows console encoding for emojis
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# ============================================================================
# CONFIGURATION - Edit these values
# ============================================================================

# Load API key from environment or .env file
def load_api_key():
    """Load OpenWeatherMap API key from environment or .env file"""
    # Try environment variable first
    api_key = os.environ.get('OPENWEATHER_API_KEY')
    if api_key:
        return api_key
    
    # Try .env file in multiple locations (for PyInstaller compatibility)
    possible_locations = [
        Path(__file__).parent / '.env',  # Same directory as script
        Path(sys.executable).parent / '.env',  # Same directory as executable
        Path.cwd() / '.env',  # Current working directory
    ]
    
    for env_file in possible_locations:
        if env_file.exists():
            try:
                with open(env_file, 'r', encoding='utf-8') as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith('#') and '=' in line:
                            key, value = line.split('=', 1)
                            if key.strip() == 'OPENWEATHER_API_KEY':
                                return value.strip()
            except Exception as e:
                print(f"Warning: Could not read {env_file}: {e}")
                continue
    
    return None

OPENWEATHER_API_KEY = load_api_key()

# Output filename
OUTPUT_FILENAME = "WeatherForecast_Report.html"

# Upload destinations (set to True to enable)
UPLOAD_TO_GDRIVE = False
UPLOAD_TO_GITHUB = False

# Google Drive settings (if enabled)
GDRIVE_FOLDER_ID = None  # Optional: specific folder ID

# GitHub settings (if enabled)
GITHUB_TOKEN = "YOUR_GITHUB_TOKEN_HERE"
GITHUB_REPO = "weather-reports"

# Your location (will be highlighted in yellow)
YOUR_LOCATION = "Zahora"

# API usage tracking file
API_USAGE_FILE = "api_usage.json"

# Daily API call limit (free tier)
API_CALL_LIMIT = 1000

# ============================================================================
# CITIES TO MONITOR
# ============================================================================

CITIES = [
    ('Huelva', 'ES'),
    ('Cádiz', 'ES'),
    ('Zahora', 'ES'),
    ('Tarifa', 'ES'),
    ('Algeciras', 'ES'),
    ('Marbella', 'ES'),
    ('Motril', 'ES'),
    ('Águilas', 'ES'),
    ('Carboneras', 'ES'),
    ('Cartagena', 'ES'),
    ('Sagres', 'PT'),
    ('Portimão', 'PT'),
    ('Tavira', 'PT'),
    ('Faro', 'PT'),
    ('Tangier', 'MA'),
    ('Casablanca', 'MA'),
    ('Rabat', 'MA'),
    ('Essaouira', 'MA'),
    ('Safi', 'MA'),
    ('Agadir', 'MA'),
    ('Marrakech', 'MA'),
    ('Las Palmas', 'ES'),
    ('Los Cristianos', 'ES'),
    ('San Sebastian de la Gomera', 'ES'),
    ('Valverde', 'ES'),
    ('Santa Cruz de la Palma', 'ES'),
    ('Arrecife', 'ES'),
    ('Puerto del Rosario', 'ES'),
    ('Draguignan', 'FR'),
    ('La Spezia', 'IT'),
    ('Olbia', 'IT'),
    ('Cefalù', 'IT'),
    ('München', 'DE'),
]

# Historical sunshine data (5-year climate normals for January)
HISTORICAL_SUNSHINE = {
    'Huelva': 5.2, 'Cádiz': 4.8, 'Zahora': 4.9, 'Tarifa': 4.5,
    'Algeciras': 4.6, 'Marbella': 5.0, 'Motril': 5.1, 'Águilas': 5.3,
    'Carboneras': 5.2, 'Cartagena': 5.0, 'Sagres': 5.5, 'Portimão': 5.8,
    'Tavira': 5.7, 'Faro': 5.9, 'Tangier': 4.8, 'Casablanca': 4.9,
    'Rabat': 5.0, 'Essaouira': 5.2, 'Safi': 5.3, 'Agadir': 6.1,
    'Marrakech': 6.0, 'Las Palmas': 6.8, 'Los Cristianos': 7.2,
    'San Sebastian de la Gomera': 7.1, 'Valverde': 6.9,
    'Santa Cruz de la Palma': 7.0, 'Arrecife': 7.1,
    'Puerto del Rosario': 7.0, 'Draguignan': 2.5, 'La Spezia': 2.3,
    'Olbia': 3.1, 'Cefalù': 3.4, 'München': 1.8,
}

# ============================================================================
# API USAGE TRACKING
# ============================================================================

def load_api_usage():
    """Load API usage tracking data"""
    try:
        if os.path.exists(API_USAGE_FILE):
            with open(API_USAGE_FILE, 'r') as f:
                data = json.load(f)
                # Check if date has changed
                today = datetime.now().strftime('%Y-%m-%d')
                if data.get('date') != today:
                    # Reset counter for new day
                    return {'date': today, 'calls': 0}
                return data
    except:
        pass
    # Default if file doesn't exist or error
    return {'date': datetime.now().strftime('%Y-%m-%d'), 'calls': 0}

def save_api_usage(usage_data):
    """Save API usage tracking data"""
    try:
        with open(API_USAGE_FILE, 'w') as f:
            json.dump(usage_data, f, indent=2)
    except Exception as e:
        print(f"⚠️  Warning: Could not save API usage data: {e}")

def check_api_limit(usage_data, calls_needed, force=False):
    """Check if we would exceed API limit"""
    calls_after = usage_data['calls'] + calls_needed
    if calls_after > API_CALL_LIMIT and not force:
        return False, usage_data['calls'], calls_needed
    return True, usage_data['calls'], calls_needed

def increment_api_calls(usage_data, count=1):
    """Increment API call counter"""
    usage_data['calls'] += count
    save_api_usage(usage_data)
    return usage_data

# ============================================================================
# HISTORICAL DATA FETCHING
# ============================================================================

def fetch_historical_sunshine(lat, lon, city, usage_data, force=False):
    """
    Fetch 3-day historical sunshine average for 5 years
    Returns (average_sunshine, api_calls_made)
    """
    # Calculate 3 days from today for the past 5 years (2021-2025)
    today = datetime.now()
    years = [2021, 2022, 2023, 2024, 2025]
    
    sun_hours_total = 0
    days_collected = 0
    api_calls_made = 0
    
    for year in years:
        for day_offset in range(3):  # 3 days
            # Check API limit before each call
            can_proceed, current, needed = check_api_limit(usage_data, 1, force)
            if not can_proceed:
                print(f"\n⚠️  API limit would be exceeded ({current} + 1 > {API_CALL_LIMIT})")
                print(f"   Stopping historical data fetch for {city}")
                return None, api_calls_made
            
            try:
                target_date = today.replace(year=year) + timedelta(days=day_offset)
                date_str = target_date.strftime('%Y-%m-%d')
                
                hist_url = "https://api.openweathermap.org/data/3.0/onecall/day_summary"
                params = {
                    'lat': lat,
                    'lon': lon,
                    'date': date_str,
                    'appid': OPENWEATHER_API_KEY,
                    'units': 'metric'
                }
                
                response = requests.get(hist_url, params=params, timeout=10)
                response.raise_for_status()
                hist_data = response.json()
                
                api_calls_made += 1
                usage_data = increment_api_calls(usage_data, 1)
                
                if 'cloud_cover' in hist_data and 'afternoon' in hist_data['cloud_cover']:
                    clouds = hist_data['cloud_cover']['afternoon']
                    
                    # Estimate day length based on month
                    month = target_date.month
                    if month in [12, 1, 2]:
                        day_length_hours = 10  # Winter
                    elif month in [6, 7, 8]:
                        day_length_hours = 14  # Summer
                    else:
                        day_length_hours = 12  # Spring/Fall
                    
                    sun_hours = day_length_hours * (1 - clouds / 100)
                    sun_hours_total += sun_hours
                    days_collected += 1
                
                time.sleep(0.05)  # Shorter delay since we're making more calls
                
            except Exception as e:
                continue
    
    if days_collected >= 10:  # Need at least 10 of 15 days
        avg_sunshine = sun_hours_total / days_collected
        return round(avg_sunshine, 1), api_calls_made
    else:
        return None, api_calls_made

# ============================================================================
# WEATHER DATA FETCHING
# ============================================================================

def fetch_weather_data(force=False):
    """Fetch weather forecast data for all cities"""
    print("\n" + "="*70)
    print("🌤️  AUTOMATED WEATHER FORECAST REPORT GENERATOR")
    print("="*70)
    print(f"\n📅 Running at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Load API usage tracking
    usage_data = load_api_usage()
    print(f"📊 API calls today: {usage_data['calls']}/{API_CALL_LIMIT}")
    
    # Load city data from Excel
    try:
        import pandas as pd
        df_cities = pd.read_excel('cities.xlsx', engine='openpyxl')
        # Build city list from Excel
        cities_to_fetch = list(zip(df_cities['City'], df_cities['Country'], df_cities['State']))
        use_excel = True
        print(f"🌍 Loaded {len(df_cities)} cities from cities.xlsx")
        
        # Estimate total API calls needed
        # Per city: 1 geocoding + 1 forecast + 15 historical = 17 calls
        # (Actually geocoding is cached so usually just 16)
        total_calls_needed = len(df_cities) * 16
        print(f"📈 Estimated API calls needed: ~{total_calls_needed} (forecast + historical)")
        
        # Check if we would exceed limit
        can_proceed, current, needed = check_api_limit(usage_data, total_calls_needed, force)
        if not can_proceed:
            print(f"\n⚠️  WARNING: Would exceed daily API limit!")
            print(f"   Current: {current} calls")
            print(f"   Needed: ~{needed} calls")
            print(f"   Limit: {API_CALL_LIMIT} calls/day")
            print(f"\n💡 Use --force flag to override this limit")
            print(f"   Example: py {os.path.basename(__file__)} --force")
            sys.exit(1)
        
        if force and usage_data['calls'] + total_calls_needed > API_CALL_LIMIT:
            print(f"\n⚠️  FORCE MODE: Proceeding despite API limit ({current} + ~{needed} > {API_CALL_LIMIT})")
        
        print()
        
    except Exception as e:
        print(f"⚠️ Warning: Could not load cities.xlsx: {e}")
        print(f"🌍 Fetching data for {len(CITIES)} cities (no State data)...\n")
        cities_to_fetch = [(city, country, '') for city, country in CITIES]
        use_excel = False

    results = []
    your_location_daily = None

    for idx, (city, country, state) in enumerate(cities_to_fetch, 1):
        try:
            # Get coordinates
            geo_url = f"http://api.openweathermap.org/geo/1.0/direct"
            params = {'q': f"{city},{country}", 'limit': 1, 'appid': OPENWEATHER_API_KEY}
            response = requests.get(geo_url, params=params, timeout=10)
            response.raise_for_status()
            geo_data = response.json()

            if not geo_data:
                print(f"[{idx:2d}/{len(cities_to_fetch)}] {city:25s} ✗ Not found")
                continue

            lat, lon = geo_data[0]['lat'], geo_data[0]['lon']

            # Get forecast
            forecast_url = "https://api.openweathermap.org/data/3.0/onecall"
            params = {
                'lat': lat, 'lon': lon, 
                'exclude': 'current,minutely,hourly,alerts',
                'appid': OPENWEATHER_API_KEY,
                'units': 'metric'
            }
            response = requests.get(forecast_url, params=params, timeout=10)
            response.raise_for_status()
            forecast_data = response.json()

            daily_forecasts = forecast_data.get('daily', [])[:8]

            daily_sun_hours = []
            daily_temps_max = []
            daily_temps_min = []
            daily_precip = []

            for day in daily_forecasts:
                clouds = day.get('clouds', 50)
                sunrise = day.get('sunrise', 0)
                sunset = day.get('sunset', 0)

                if sunrise and sunset:
                    day_length_hours = (sunset - sunrise) / 3600
                else:
                    day_length_hours = 12

                sun_hours = day_length_hours * (1 - clouds / 100)
                daily_sun_hours.append(round(sun_hours, 2))

                temp_data = day.get('temp', {})
                temp_max = temp_data.get('max', 0) if isinstance(temp_data, dict) else temp_data
                temp_min = temp_data.get('min', 0) if isinstance(temp_data, dict) else temp_data
                precip = day.get('rain', 0)

                daily_temps_max.append(round(temp_max, 1))
                daily_temps_min.append(round(temp_min, 1))
                daily_precip.append(round(precip, 1))

            # Ensure 8 days
            while len(daily_sun_hours) < 8:
                daily_sun_hours.append(0.0)
                daily_temps_max.append(0.0)
                daily_temps_min.append(0.0)
                daily_precip.append(0.0)

            avg_3_days_sun = round(sum(daily_sun_hours[1:4]) / 3, 1)
            avg_8_days_sun = round(sum(daily_sun_hours[:8]) / 8, 1)
            avg_temp_3_days = round(sum(daily_temps_max[1:4]) / 3, 1)
            avg_temp_8_days = round(sum(daily_temps_max[:8]) / 8, 1)
            
            # Fetch 3-day/5-year historical sunshine average
            hist_sunshine, hist_calls = fetch_historical_sunshine(lat, lon, city, usage_data, force)
            if hist_sunshine is None:
                # Use fallback value if historical fetch failed
                hist_sunshine = HISTORICAL_SUNSHINE.get(city, 0.0)
                print(f"[{idx:2d}/{len(cities_to_fetch)}] {city:25s} ✓ (forecast only, hist failed)")
            else:
                print(f"[{idx:2d}/{len(cities_to_fetch)}] {city:25s} ✓ (+{hist_calls} hist calls)")

            result = {
                'City': city,
                'Country': country,
                'State': state,
                'Avg Sun Hours/Day (3 days)': avg_3_days_sun,
                'Avg Sun Hours/Day (8 days)': avg_8_days_sun,
                'Avg Temp next 3 days (°C)': avg_temp_3_days,
                'Avg Temp 8 days (°C)': avg_temp_8_days,
                'Hist Avg Sun Hours (3d/5y)': hist_sunshine,
            }

            # Save detailed daily data for your location
            if city == YOUR_LOCATION:
                today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
                your_location_daily = []
                for i in range(8):
                    date = today + timedelta(days=i)
                    date_str = date.strftime('%a %d.%m')
                    your_location_daily.append({
                        'Date': date_str,
                        'Sun Hours': daily_sun_hours[i],
                        'Temp Max': daily_temps_max[i],
                        'Temp Min': daily_temps_min[i],
                        'Precip': daily_precip[i],
                    })

            results.append(result)
            
            # Increment API call counter for the forecast call
            usage_data = increment_api_calls(usage_data, 1)

        except Exception as e:
            print(f"[{idx:2d}/{len(cities_to_fetch)}] {city:25s} ✗ Error: {str(e)[:40]}")
    
    # Save final API usage count
    save_api_usage(usage_data)

    print(f"\n✅ Fetched data for {len(results)}/{len(cities_to_fetch)} cities")
    print(f"📊 Total API calls made: {usage_data['calls']}/1000")
    return results, your_location_daily

# ============================================================================
# HTML GENERATION
# ============================================================================

def get_weather_icon(hours):
    """Get weather icon based on sunshine hours"""
    if hours < 2:
        return ('☁️', 'Cloudy')
    elif hours < 5:
        return ('⛅', 'Partly Sunny')
    else:
        return ('☀️', 'Sunny')

def generate_html(df, your_location_daily):
    """Generate HTML report"""
    print("\n📄 Generating HTML report...")

    df['Rank'] = df['Avg Sun Hours/Day (8 days)'].rank(ascending=False, method='min').astype(int)
    df = df[['Rank', 'City', 'Country', 'State', 'Avg Sun Hours/Day (3 days)', 'Avg Sun Hours/Day (8 days)',
             'Avg Temp next 3 days (°C)', 'Avg Temp 8 days (°C)', 'Hist Avg Sun Hours (3d/5y)']]

    your_data = df[df['City'] == YOUR_LOCATION].iloc[0] if len(df[df['City'] == YOUR_LOCATION]) > 0 else None
    now_str = datetime.now().strftime('%d %B %Y at %H:%M CET')

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>☀️ Weather Forecast Analysis - {YOUR_LOCATION}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
            line-height: 1.4;
        }}
        h1 {{
            text-align: center;
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            margin-bottom: 20px;
        }}
        .metadata {{
            text-align: center;
            color: #7f8c8d;
            margin-bottom: 20px;
            font-size: 0.95em;
            background: white;
            padding: 15px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .metadata strong {{
            color: #34495e;
        }}
        hr {{
            border: none;
            border-top: 2px solid #bdc3c7;
            margin: 30px 0;
        }}
        h2 {{
            color: #2c3e50;
            border-left: 5px solid #3498db;
            padding-left: 10px;
            margin-top: 30px;
            font-size: 1.3em;
        }}
        .summary {{
            background-color: #ecf0f1;
            padding: 15px;
            border-radius: 5px;
            margin: 15px 0;
            font-size: 1em;
        }}
        .summary strong {{
            color: #2980b9;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            background-color: white;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            margin: 20px 0;
            border-radius: 8px;
            overflow: hidden;
        }}
        th {{
            background-color: #3498db;
            color: white;
            padding: 12px 8px;
            text-align: center;
            font-weight: bold;
            font-size: 0.9em;
        }}
        td {{
            padding: 10px 8px;
            border-bottom: 1px solid #ecf0f1;
            text-align: right;
            font-size: 0.9em;
        }}
        td:first-child, td:nth-child(2), td:nth-child(3) {{
            text-align: left;
        }}
        tr:hover {{
            background-color: #f8f9fa;
        }}
        .highlight-row {{
            background-color: #ffff00 !important;
            font-weight: bold;
        }}
        .sun-indicator {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 3px;
            font-size: 1.1em;
            padding: 2px 4px;
            border-radius: 3px;
        }}
        .legend {{
            background-color: #e8f4f8;
            padding: 15px;
            border-radius: 5px;
            margin: 15px 0;
            font-size: 0.9em;
            border-left: 4px solid #3498db;
        }}
        .notes {{
            background-color: #fff3cd;
            padding: 15px;
            border-radius: 5px;
            border-left: 4px solid #ffc107;
            margin: 20px 0;
            font-size: 0.9em;
            line-height: 1.5;
        }}
        .footer {{
            text-align: center;
            color: #95a5a6;
            font-size: 0.85em;
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #bdc3c7;
        }}
        @media (max-width: 768px) {{
            table {{
                font-size: 0.8em;
            }}
            th, td {{
                padding: 6px 4px;
            }}
        }}
    </style>
</head>
<body>
    <h1>☀️ Weather Forecast Analysis</h1>

    <div class="metadata">
        <p>
            <strong>📍 Location:</strong> {YOUR_LOCATION} | 
            <strong>📅 Generated:</strong> {now_str} | 
            <strong>🌍 Cities:</strong> {len(df)}
        </p>
    </div>

    <hr>
"""

    # Section 1: Your location detailed forecast
    if your_data is not None and your_location_daily:
        html += f"""
    <h2>📍 Section 1: {YOUR_LOCATION} - 8-Day Detailed Forecast</h2>

    <div class="summary">
        <strong>Summary:</strong> Rank #{int(your_data['Rank'])}/{len(df)} | 
        3-day sun avg: {your_data['Avg Sun Hours/Day (3 days)']:.1f}h/day | 
        3-day temp avg: {your_data['Avg Temp next 3 days (°C)']:.1f}°C | 
        8-day sun avg: {your_data['Avg Sun Hours/Day (8 days)']:.1f}h/day | 
        8-day temp avg: {your_data['Avg Temp 8 days (°C)']:.1f}°C
    </div>

    <table>
        <thead>
            <tr>
                <th>Date</th>
                <th>Sunshine Hours</th>
                <th>Temp Max (°C)</th>
                <th>Temp Min (°C)</th>
                <th>Precipitation (mm)</th>
            </tr>
        </thead>
        <tbody>
"""

        for day_data in your_location_daily:
            icon, label = get_weather_icon(day_data['Sun Hours'])
            html += f"""
            <tr>
                <td>{day_data['Date']}</td>
                <td style="text-align: center;">
                    <span class="sun-indicator" title="{label}">
                        {icon} {day_data['Sun Hours']:.1f}h
                    </span>
                </td>
                <td>{day_data['Temp Max']:.1f}</td>
                <td>{day_data['Temp Min']:.1f}</td>
                <td>{day_data['Precip']:.1f}</td>
            </tr>
"""

        html += """
        </tbody>
    </table>
"""

    # Section 2: All locations comparison
    html += """
    <h2>📊 Section 2: All Locations - Comparison</h2>

    <p>Cities organized geographically by country. Weather icons show sunshine conditions:</p>

    <div class="legend">
        <span style="margin-right: 15px;"><span class="sun-indicator">☁️</span> Cloudy &lt;2h</span>
        <span style="margin-right: 15px;"><span class="sun-indicator">⛅</span> Partly Sunny 2-5h</span>
        <span style="margin-right: 15px;"><span class="sun-indicator">☀️</span> Sunny &gt;5h</span>
        <span>| Plus 5-year historical January averages for comparison.</span>
    </div>

    <table>
        <thead>
            <tr>
                <th>Rank</th>
                <th>City</th>
                <th>State</th>
                <th>3d Sun</th>
                <th>8d Sun</th>
                <th>3d Temp</th>
                <th>8d Temp</th>
                <th>Hist 3d</th>
            </tr>
        </thead>
        <tbody>
"""

    # Group by country and add country header rows
    current_country = None
    for _, row in df.iterrows():
        # Add country header row when country changes
        if row['Country'] != current_country:
            current_country = row['Country']
            # Get full country name
            country_names = {
                'ES': '🇪🇸 Spain',
                'PT': '🇵🇹 Portugal',
                'MA': '🇲🇦 Morocco',
                'FR': '🇫🇷 France',
                'IT': '🇮🇹 Italy',
                'DE': '🇩🇪 Germany'
            }
            country_display = country_names.get(current_country, current_country)
            html += f"""
            <tr class="country-header">
                <td colspan="8" style="background-color: #e8f4f8; font-weight: bold; text-align: left; padding: 8px;">
                    {country_display}
                </td>
            </tr>
"""
        
        is_highlight = (row['City'] == YOUR_LOCATION)
        row_class = ' class="highlight-row"' if is_highlight else ''

        icon_3d, _ = get_weather_icon(row['Avg Sun Hours/Day (3 days)'])
        icon_8d, _ = get_weather_icon(row['Avg Sun Hours/Day (8 days)'])
        icon_hist, _ = get_weather_icon(row['Hist Avg Sun Hours (3d/5y)'])

        html += f"""
            <tr{row_class}>
                <td>{int(row['Rank'])}</td>
                <td>{row['City']}</td>
                <td>{row['State']}</td>
                <td style="text-align: center;">
                    <span class="sun-indicator">
                        {icon_3d} {row['Avg Sun Hours/Day (3 days)']:.1f}h
                    </span>
                </td>
                <td style="text-align: center;">
                    <span class="sun-indicator">
                        {icon_8d} {row['Avg Sun Hours/Day (8 days)']:.1f}h
                    </span>
                </td>
                <td>{row['Avg Temp next 3 days (°C)']:.1f}</td>
                <td>{row['Avg Temp 8 days (°C)']:.1f}</td>
                <td style="text-align: center;">
                    <span class="sun-indicator">
                        {icon_hist} {row['Hist Avg Sun Hours (3d/5y)']:.1f}h
                    </span>
                </td>
            </tr>
"""

    html += f"""
        </tbody>
    </table>

    <div class="legend">
        <strong>Legend:</strong> Yellow row = {YOUR_LOCATION} (your location) | 
        3d = 3-day forecast average | 
        8d = 8-day forecast average | 
        Hist 3d = 3-day/5-year historical average (2021-2025)
    </div>

    <h2>📝 Notes</h2>

    <div class="notes">
        <strong>Sunshine hours</strong> estimated from cloud coverage and day length.<br>
        <strong>Historical data</strong> represents 5-year climate normals (2020-2024).<br>
        <strong>Rankings</strong> based on 8-day forecast sunshine hours.<br>
        <strong>Data sources:</strong> OpenWeatherMap API<br>
        <strong>Auto-generated</strong> by Python script
    </div>

    <div class="footer">
        Generated: {now_str} | Automated Weather Report System
    </div>
</body>
</html>
"""

    return html

# ============================================================================
# CLOUD UPLOAD FUNCTIONS
# ============================================================================

def upload_to_google_drive(filename):
    """Upload file to Google Drive"""
    try:
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from google.auth.transport.requests import Request
        from googleapiclient.discovery import build
        from googleapiclient.http import MediaFileUpload
        import pickle

        print("\n📤 Uploading to Google Drive...")

        SCOPES = ['https://www.googleapis.com/auth/drive.file']
        creds = None

        if os.path.exists('token.pickle'):
            with open('token.pickle', 'rb') as token:
                creds = pickle.load(token)

        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    'credentials.json', SCOPES)
                creds = flow.run_local_server(port=0)

            with open('token.pickle', 'wb') as token:
                pickle.dump(creds, token)

        service = build('drive', 'v3', credentials=creds)

        file_metadata = {'name': filename}
        if GDRIVE_FOLDER_ID:
            file_metadata['parents'] = [GDRIVE_FOLDER_ID]

        media = MediaFileUpload(filename, mimetype='text/html')
        file = service.files().create(
            body=file_metadata,
            media_body=media,
            fields='id, webViewLink'
        ).execute()

        print(f"✅ Uploaded to Google Drive!")
        print(f"🔗 Link: {file.get('webViewLink')}")
        return True

    except ImportError:
        print("❌ Google Drive upload requires: pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client")
        return False
    except Exception as e:
        print(f"❌ Google Drive upload failed: {str(e)}")
        return False

def upload_to_github_repo(filename):
    """Upload file to GitHub repository"""
    try:
        from github import Github

        print("\n📤 Uploading to GitHub...")

        g = Github(GITHUB_TOKEN)
        user = g.get_user()

        try:
            repo = user.get_repo(GITHUB_REPO)
        except:
            repo = user.create_repo(
                GITHUB_REPO,
                description="Automated weather forecast reports",
                private=False
            )
            print(f"✅ Created new repository: {GITHUB_REPO}")

        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        file_path = f"reports/{filename}"
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')

        try:
            contents = repo.get_contents(file_path)
            repo.update_file(
                file_path,
                f"Update weather report - {timestamp}",
                content,
                contents.sha
            )
            print(f"✅ Updated {filename} on GitHub")
        except:
            repo.create_file(
                file_path,
                f"Add weather report - {timestamp}",
                content
            )
            print(f"✅ Uploaded {filename} to GitHub")

        raw_url = f"https://raw.githubusercontent.com/{user.login}/{GITHUB_REPO}/main/{file_path}"
        web_url = f"https://github.com/{user.login}/{GITHUB_REPO}/blob/main/{file_path}"

        print(f"🔗 Raw URL: {raw_url}")
        print(f"🔗 Web URL: {web_url}")
        return True

    except ImportError:
        print("❌ GitHub upload requires: pip install PyGithub")
        return False
    except Exception as e:
        print(f"❌ GitHub upload failed: {str(e)}")
        return False

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Main execution function"""
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Weather Forecast Automation')
    parser.add_argument('--force', action='store_true', 
                       help='Force execution even if daily API call limit (1000) is reached')
    args = parser.parse_args()

    # Validate API key
    if not OPENWEATHER_API_KEY:
        print("\n❌ ERROR: OpenWeatherMap API key not found!")
        print("   Get a free key at: https://openweathermap.org/api")
        print("\n   Set it using one of these methods:")
        print("   1. Create a .env file with: OPENWEATHER_API_KEY=your_key_here")
        print("   2. Set environment variable: set OPENWEATHER_API_KEY=your_key_here")
        print("\n   The .env file should be in the same folder as this executable.")
        print(f"   Current folder: {Path(sys.executable).parent if getattr(sys, 'frozen', False) else Path.cwd()}")
        print("\n   See .env.example for template\n")
        sys.exit(1)

    # Fetch weather data (with force flag)
    results, your_location_daily = fetch_weather_data(force=args.force)

    if not results:
        print("\n❌ No data fetched. Exiting.")
        sys.exit(1)

    # Create DataFrame
    df = pd.DataFrame(results)
    
    # First, rank by 8-day sunshine hours (best to worst)
    df = df.sort_values(by='Avg Sun Hours/Day (8 days)', ascending=False)
    df['Rank'] = range(1, len(df) + 1)
    
    # Then sort by Country, State, City for better grouping in table
    df = df.sort_values(by=['Country', 'State', 'City'], ascending=[True, True, True])
    
    # Reset index after sorting
    df = df.reset_index(drop=True)

    # Generate HTML
    html_content = generate_html(df, your_location_daily)

    # Save HTML file
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"\n✅ HTML report saved: {OUTPUT_FILENAME}")
    print(f"   File size: {len(html_content)/1024:.1f} KB")

    # Upload to cloud services
    if UPLOAD_TO_GDRIVE:
        upload_to_google_drive(OUTPUT_FILENAME)

    if UPLOAD_TO_GITHUB:
        upload_to_github_repo(OUTPUT_FILENAME)

    print("\n" + "="*70)
    print("✅ COMPLETED SUCCESSFULLY")
    print("="*70)
    print(f"\n📄 Open the file: {OUTPUT_FILENAME}")
    print("\n💡 TIP: Schedule this script to run automatically!")
    print("   - Linux/Mac: Use cron")
    print("   - Windows: Use Task Scheduler")
    print()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ Cancelled by user")
    except Exception as e:
        print(f"\n\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        # Pause before closing (especially useful for double-click execution)
        if sys.platform == 'win32' and not sys.stdin.isatty():
            input("\nPress Enter to close...")

