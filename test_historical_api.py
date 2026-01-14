"""
Test OpenWeather Historical API access with current API key
"""
import requests
from datetime import datetime

API_KEY = 'ba3c45f2c719759f9d4ed60f5d21964a'

# Test with one location - Jerez de la Frontera
lat, lon = 36.6817, -6.1377

# Test for one day in January 2025
test_date = datetime(2025, 1, 15, 12, 0, 0)
timestamp = int(test_date.timestamp())

print("="*70)
print("Testing OpenWeather Historical API Access")
print("="*70)
print(f"\nLocation: Jerez de la Frontera (Lat: {lat}, Lon: {lon})")
print(f"Date: {test_date.strftime('%Y-%m-%d')}")
print(f"Timestamp: {timestamp}")

# Try Historical Weather API (One Call 3.0)
print("\n🔍 Testing One Call 3.0 Historical API...")
hist_url = "https://api.openweathermap.org/data/3.0/onecall/timemachine"
params = {
    'lat': lat,
    'lon': lon,
    'dt': timestamp,
    'appid': API_KEY,
    'units': 'metric'
}

try:
    response = requests.get(hist_url, params=params, timeout=10)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text[:500]}...")
    
    if response.status_code == 200:
        data = response.json()
        print("\n✅ SUCCESS! Historical API is accessible")
        print(f"Data keys: {list(data.keys())}")
        if 'data' in data and len(data['data']) > 0:
            day_data = data['data'][0]
            print(f"Temperature: {day_data.get('temp', 'N/A')}°C")
            print(f"Cloud coverage: {day_data.get('clouds', 'N/A')}%")
            print(f"Sunrise: {day_data.get('sunrise', 'N/A')}")
            print(f"Sunset: {day_data.get('sunset', 'N/A')}")
    elif response.status_code == 401:
        print("\n❌ API Key authentication failed")
        print("Check if the API key has access to Historical data")
    elif response.status_code == 404:
        print("\n❌ Endpoint not found - may need different URL")
    elif response.status_code == 429:
        print("\n❌ Rate limit exceeded")
    else:
        print(f"\n❌ Unexpected error: {response.status_code}")
        
except Exception as e:
    print(f"\n❌ Error: {str(e)}")

print("\n" + "="*70)
