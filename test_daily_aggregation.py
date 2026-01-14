#!/usr/bin/env python3
"""
Test the Daily Aggregation API endpoint
"""

import requests
from datetime import datetime, timedelta
import json

API_KEY = "ba3c45f2c719759f9d4ed60f5d21964a"

# Test for Huelva, Spain
lat, lon = 37.2614, -6.9447
city = "Huelva, Spain"

# Get one day of historical data from last year
target_date = datetime(2025, 1, 14)
date_str = target_date.strftime('%Y-%m-%d')

print(f"Testing Daily Aggregation API")
print(f"Location: {city} (lat={lat}, lon={lon})")
print(f"Date: {date_str}")
print()

# Call Daily Aggregation API
url = "https://api.openweathermap.org/data/3.0/onecall/day_summary"
params = {
    'lat': lat,
    'lon': lon,
    'date': date_str,
    'units': 'metric',
    'appid': API_KEY
}

try:
    response = requests.get(url, params=params, timeout=10)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        
        print(f"✓ SUCCESS!\n")
        print(f"Response data:")
        print(json.dumps(data, indent=2))
        
        print()
        print("Key weather data:")
        if 'cloud_cover' in data and 'afternoon' in data['cloud_cover']:
            clouds = data['cloud_cover']['afternoon']
            print(f"  Cloud cover (afternoon): {clouds}%")
            
            # Calculate sunshine hours
            day_length = 10  # Winter day length
            sun_hours = day_length * (1 - clouds / 100)
            print(f"  Estimated sunshine hours: {sun_hours:.1f}h (based on {day_length}h day length)")
        
        if 'temperature' in data:
            temp = data['temperature']
            print(f"  Temperature:")
            print(f"    Min: {temp.get('min', 'N/A')}°C")
            print(f"    Max: {temp.get('max', 'N/A')}°C")
            print(f"    Afternoon: {temp.get('afternoon', 'N/A')}°C")
        
        if 'precipitation' in data:
            precip = data['precipitation']
            print(f"  Precipitation: {precip.get('total', 'N/A')}mm")
        
    else:
        print(f"✗ ERROR!")
        print(f"Response: {response.text}")
        
except Exception as e:
    print(f"✗ EXCEPTION: {e}")
