#!/usr/bin/env python3
"""
Test if Timemachine API accepts date ranges
"""

import requests
from datetime import datetime, timedelta
import json

API_KEY = "ba3c45f2c719759f9d4ed60f5d21964a"

# Test for Huelva, Spain
lat, lon = 37.2614, -6.9447

# Get 8 days of historical data from last year (Jan 14-21, 2025)
start_date = datetime(2025, 1, 14, 12, 0, 0)
end_date = datetime(2025, 1, 22, 12, 0, 0)

start_unix = int(start_date.timestamp())
end_unix = int(end_date.timestamp())

print(f"Testing Timemachine API with date range:")
print(f"Location: Huelva, Spain (lat={lat}, lon={lon})")
print(f"Period: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')} (8 days)")
print()

# Test 1: Try with start parameter only
print("="*70)
print("TEST 1: Single timestamp (current working method)")
print("="*70)
url = "https://api.openweathermap.org/data/3.0/onecall/timemachine"
params = {
    'lat': lat,
    'lon': lon,
    'dt': start_unix,
    'units': 'metric',
    'appid': API_KEY
}

try:
    response = requests.get(url, params=params, timeout=10)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"✓ SUCCESS - Returns {len(data.get('data', []))} hourly records")
        if 'data' in data and len(data['data']) > 0:
            dt_first = datetime.fromtimestamp(data['data'][0]['dt'])
            dt_last = datetime.fromtimestamp(data['data'][-1]['dt'])
            print(f"  Time range: {dt_first} to {dt_last}")
    else:
        print(f"✗ ERROR: {response.text}")
except Exception as e:
    print(f"✗ EXCEPTION: {e}")

print()

# Test 2: Try with start and end parameters
print("="*70)
print("TEST 2: With start and end timestamps")
print("="*70)
params2 = {
    'lat': lat,
    'lon': lon,
    'dt': start_unix,
    'start': start_unix,
    'end': end_unix,
    'units': 'metric',
    'appid': API_KEY
}

try:
    response2 = requests.get(url, params=params2, timeout=10)
    print(f"Status: {response2.status_code}")
    if response2.status_code == 200:
        data2 = response2.json()
        print(f"✓ SUCCESS - Returns {len(data2.get('data', []))} hourly records")
        if 'data' in data2 and len(data2['data']) > 0:
            dt_first = datetime.fromtimestamp(data2['data'][0]['dt'])
            dt_last = datetime.fromtimestamp(data2['data'][-1]['dt'])
            print(f"  Time range: {dt_first} to {dt_last}")
            hours = len(data2['data'])
            print(f"  Total hours: {hours} (expected ~192 for 8 days)")
    else:
        print(f"✗ ERROR: {response2.text}")
except Exception as e:
    print(f"✗ EXCEPTION: {e}")

print()

# Test 3: Check API documentation for parameters
print("="*70)
print("TEST 3: Without dt, only start/end")
print("="*70)
params3 = {
    'lat': lat,
    'lon': lon,
    'start': start_unix,
    'end': end_unix,
    'units': 'metric',
    'appid': API_KEY
}

try:
    response3 = requests.get(url, params=params3, timeout=10)
    print(f"Status: {response3.status_code}")
    if response3.status_code == 200:
        data3 = response3.json()
        print(f"✓ SUCCESS - Returns {len(data3.get('data', []))} hourly records")
        if 'data' in data3 and len(data3['data']) > 0:
            dt_first = datetime.fromtimestamp(data3['data'][0]['dt'])
            dt_last = datetime.fromtimestamp(data3['data'][-1]['dt'])
            print(f"  Time range: {dt_first} to {dt_last}")
            hours = len(data3['data'])
            print(f"  Total hours: {hours} (expected ~192 for 8 days)")
    else:
        print(f"✗ ERROR: {response3.text}")
except Exception as e:
    print(f"✗ EXCEPTION: {e}")
