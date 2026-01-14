"""
Test if OpenWeather API supports bulk historical data requests
Testing different approaches to minimize API calls
"""
import requests
from datetime import datetime, timedelta
import json

API_KEY = 'ba3c45f2c719759f9d4ed60f5d21964a'
lat, lon = 36.6817, -6.1377  # Jerez

print("="*70)
print("Testing OpenWeather Historical Data API Options")
print("="*70)

# Test 1: Single timemachine call (what we currently use)
print("\n📍 Test 1: One Call Timemachine API (single timestamp)")
test_date = datetime(2025, 1, 15, 12, 0, 0)
hist_url = "https://api.openweathermap.org/data/3.0/onecall/timemachine"
params = {
    'lat': lat,
    'lon': lon,
    'dt': int(test_date.timestamp()),
    'appid': API_KEY
}
response = requests.get(hist_url, params=params)
print(f"Status: {response.status_code}")
if response.status_code == 200:
    data = response.json()
    print(f"Keys: {list(data.keys())}")
    print(f"Data entries: {len(data.get('data', []))}")
    print("✓ Returns single day data only")

# Test 2: Try date range parameters
print("\n📍 Test 2: Testing date range parameters")
params_range = {
    'lat': lat,
    'lon': lon,
    'start': int(datetime(2025, 1, 15, 0, 0, 0).timestamp()),
    'end': int(datetime(2025, 1, 22, 23, 59, 59).timestamp()),
    'appid': API_KEY
}
response = requests.get(hist_url, params=params_range)
print(f"Status: {response.status_code}")
print(f"Response: {response.text[:200]}")

# Test 3: Check OpenWeather History Bulk API
print("\n📍 Test 3: History Bulk API")
bulk_url = "https://history.openweathermap.org/data/2.5/history/city"
params_bulk = {
    'lat': lat,
    'lon': lon,
    'type': 'hour',
    'start': int(datetime(2025, 1, 15, 0, 0, 0).timestamp()),
    'end': int(datetime(2025, 1, 22, 23, 59, 59).timestamp()),
    'appid': API_KEY
}
response = requests.get(bulk_url, params=params_bulk)
print(f"Status: {response.status_code}")
print(f"Response: {response.text[:300]}")

# Test 4: Check standard weather history API
print("\n📍 Test 4: Standard History API")
history_url = "http://api.openweathermap.org/data/2.5/history"
params_hist = {
    'lat': lat,
    'lon': lon,
    'type': 'hour',
    'start': int(datetime(2025, 1, 15, 0, 0, 0).timestamp()),
    'end': int(datetime(2025, 1, 22, 23, 59, 59).timestamp()),
    'appid': API_KEY
}
response = requests.get(history_url, params=params_hist)
print(f"Status: {response.status_code}")
print(f"Response: {response.text[:300]}")

print("\n" + "="*70)
print("CONCLUSION:")
print("If only Test 1 works (status 200), we need 1 API call per day")
print("If any other test works, we might be able to fetch multiple days")
print("="*70)
