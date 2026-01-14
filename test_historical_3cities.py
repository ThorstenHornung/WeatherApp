#!/usr/bin/env python3
"""
Test the updated historical script with just 3 cities
"""
import requests
import pandas as pd
from datetime import datetime, timedelta
import time

API_KEY = 'ba3c45f2c719759f9d4ed60f5d21964a'

def get_coordinates(city, country):
    """Get coordinates for a city"""
    try:
        geo_url = f"http://api.openweathermap.org/geo/1.0/direct"
        params = {'q': f"{city},{country}", 'limit': 1, 'appid': API_KEY}
        response = requests.get(geo_url, params=params, timeout=10)
        response.raise_for_status()
        geo_data = response.json()
        
        if not geo_data:
            return None
        
        return geo_data[0]['lat'], geo_data[0]['lon']
    except:
        return None

# Test with 3 cities
test_cities = [
    ('Huelva', 'ES'),
    ('Faro', 'PT'),
    ('München', 'DE')
]

print("="*70)
print("Testing Daily Aggregation API with 3 cities")
print("="*70)

now = datetime.now()
one_year_ago = now.replace(year=now.year - 1)

print(f"\nHistorical period: {one_year_ago.strftime('%b %d')} - {(one_year_ago + timedelta(days=7)).strftime('%b %d, %Y')}")
print()

for idx, (city, country) in enumerate(test_cities, 1):
    try:
        coords = get_coordinates(city, country)
        if not coords:
            print(f"[{idx}/3] {city:<20} ✗ Coordinates not found")
            continue
        
        lat, lon = coords
        
        sun_hours_total = 0
        days_collected = 0
        
        print(f"[{idx}/3] {city:<20} ", end='', flush=True)
        
        for day_offset in range(8):
            try:
                target_date = one_year_ago + timedelta(days=day_offset)
                date_str = target_date.strftime('%Y-%m-%d')
                
                hist_url = "https://api.openweathermap.org/data/3.0/onecall/day_summary"
                params = {
                    'lat': lat,
                    'lon': lon,
                    'date': date_str,
                    'appid': API_KEY,
                    'units': 'metric'
                }
                
                response = requests.get(hist_url, params=params, timeout=10)
                response.raise_for_status()
                hist_data = response.json()
                
                if 'cloud_cover' in hist_data and 'afternoon' in hist_data['cloud_cover']:
                    clouds = hist_data['cloud_cover']['afternoon']
                    
                    # Estimate day length
                    month = target_date.month
                    if month in [12, 1, 2]:
                        day_length_hours = 10
                    elif month in [6, 7, 8]:
                        day_length_hours = 14
                    else:
                        day_length_hours = 12
                    
                    sun_hours = day_length_hours * (1 - clouds / 100)
                    sun_hours_total += sun_hours
                    days_collected += 1
                    print('.', end='', flush=True)
                
                time.sleep(0.1)
                
            except Exception as day_error:
                print('x', end='', flush=True)
                continue
        
        if days_collected >= 6:
            avg_sunshine = sun_hours_total / days_collected
            print(f" ✓ {avg_sunshine:.1f}h ({days_collected}/8 days)")
        else:
            print(f" ⚠️  Insufficient data ({days_collected}/8 days)")
    
    except Exception as e:
        print(f" ✗ Error: {str(e)}")

print("\n" + "="*70)
print("Test completed!")
print("="*70)
