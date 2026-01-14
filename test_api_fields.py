"""
Quick test to see all fields returned by OpenWeather Geocoding API
"""
import requests
import json

API_KEY = 'ba3c45f2c719759f9d4ed60f5d21964a'

# Test with a Canary Islands city
test_cities = [
    ("Las Palmas", "ES"),
    ("Arrecife", "ES"),
    ("München", "DE"),
    ("Jerez de la Frontera", "ES")
]

for city, country in test_cities:
    url = f"http://api.openweathermap.org/geo/1.0/direct"
    params = {
        'q': f"{city},{country}",
        'limit': 1,
        'appid': API_KEY
    }
    
    response = requests.get(url, params=params, timeout=10)
    data = response.json()
    
    if data:
        print(f"\n{'='*70}")
        print(f"{city}, {country}")
        print(f"{'='*70}")
        print(json.dumps(data[0], indent=2))
