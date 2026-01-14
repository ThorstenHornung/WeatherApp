#!/usr/bin/env python3
"""
Test OpenWeather Historical API with date range (start/end parameters)
"""

import requests
from datetime import datetime, timedelta
import json

API_KEY = "ba3c45f2c719759f9d4ed60f5d21964a"

# Test for Huelva, Spain
lat, lon = 37.2614, -6.9447

# Get 8 days of historical data from last year (Jan 14-21, 2025)
# Unix timestamps for the period
start_date = datetime(2025, 1, 14, 0, 0, 0)
end_date = datetime(2025, 1, 22, 0, 0, 0)  # End of 8th day

start_unix = int(start_date.timestamp())
end_unix = int(end_date.timestamp())

print(f"Testing Historical API with date range:")
print(f"Location: Huelva, Spain (lat={lat}, lon={lon})")
print(f"Period: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')} (8 days)")
print(f"Start timestamp: {start_unix}")
print(f"End timestamp: {end_unix}")
print()

# Call Historical API with start/end parameters
url = "https://history.openweathermap.org/data/2.5/history/city"
params = {
    'lat': lat,
    'lon': lon,
    'type': 'hour',
    'start': start_unix,
    'end': end_unix,
    'units': 'metric',
    'appid': API_KEY
}

print(f"API URL: {url}")
print(f"Parameters: {params}")
print()

try:
    response = requests.get(url, params=params, timeout=30)
    print(f"Response Status: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    print()
    
    if response.status_code == 200:
        data = response.json()
        
        print(f"✓ SUCCESS!")
        print(f"Number of hourly records returned: {data.get('cnt', 0)}")
        print(f"Message: {data.get('message', 'N/A')}")
        print()
        
        # Show first few records
        if 'list' in data and len(data['list']) > 0:
            print("First 3 records:")
            for i, record in enumerate(data['list'][:3]):
                dt = datetime.fromtimestamp(record['dt'])
                temp = record['main']['temp']
                clouds = record['clouds']['all']
                print(f"  {i+1}. {dt.strftime('%Y-%m-%d %H:%M')} - Temp: {temp}°C, Clouds: {clouds}%")
            
            print()
            print("Last 3 records:")
            for i, record in enumerate(data['list'][-3:]):
                dt = datetime.fromtimestamp(record['dt'])
                temp = record['main']['temp']
                clouds = record['clouds']['all']
                print(f"  {i+1}. {dt.strftime('%Y-%m-%d %H:%M')} - Temp: {temp}°C, Clouds: {clouds}%")
            
            print()
            print(f"Total hours covered: {len(data['list'])}")
            print(f"Expected hours for 8 days: ~192 hours (8 days × 24 hours)")
            
            # Calculate daily averages
            print()
            print("Daily cloud coverage averages:")
            daily_data = {}
            for record in data['list']:
                dt = datetime.fromtimestamp(record['dt'])
                date_key = dt.strftime('%Y-%m-%d')
                if date_key not in daily_data:
                    daily_data[date_key] = []
                daily_data[date_key].append(record['clouds']['all'])
            
            for date_key in sorted(daily_data.keys()):
                avg_clouds = sum(daily_data[date_key]) / len(daily_data[date_key])
                print(f"  {date_key}: {avg_clouds:.1f}% clouds (from {len(daily_data[date_key])} hourly readings)")
        
        # Save full response
        with open('historical_range_response.json', 'w') as f:
            json.dump(data, f, indent=2)
        print()
        print("Full response saved to: historical_range_response.json")
        
    else:
        print(f"✗ ERROR!")
        print(f"Response: {response.text}")
        
except Exception as e:
    print(f"✗ EXCEPTION: {e}")
