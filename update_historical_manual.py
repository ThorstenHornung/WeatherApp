"""
Manual Historical Data Update Script
Run this to update historical 8-day sunshine data for all cities
Fetches data from the same 8-day period one year ago
Uses Daily Aggregation API for more accurate daily averages
"""
import requests
import pandas as pd
from datetime import datetime, timedelta
import json
import os
import time

API_KEY = 'ba3c45f2c719759f9d4ed60f5d21964a'
CITIES_FILE = 'cities.xlsx'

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

def main():
    print("="*70)
    print("📊 MANUAL HISTORICAL 8-DAY SUNSHINE DATA UPDATE")
    print("="*70)
    
    now = datetime.now()
    one_year_ago = now.replace(year=now.year - 1)
    
    print(f"\n🗓️  Fetching data for the same 8-day period from 1 year ago:")
    print(f"    Current period: {now.strftime('%b %d')} - {(now + timedelta(days=7)).strftime('%b %d, %Y')}")
    print(f"    Historical period: {one_year_ago.strftime('%b %d')} - {(one_year_ago + timedelta(days=7)).strftime('%b %d, %Y')}")
    print(f"\n⚠️  This will fetch 8 days × {{n}} cities from the API")
    print("   Estimated time: ~2-3 minutes for 34 cities")
    
    confirm = input("\nProceed? (yes/no): ").strip().lower()
    if confirm not in ['yes', 'y']:
        print("❌ Cancelled")
        return
    
    # Load cities from Excel
    df = pd.read_excel(CITIES_FILE, engine='openpyxl')
    
    print(f"\n📋 Processing {len(df)} cities...\n")
    
    updated_count = 0
    failed_cities = []
    
    for idx, row in df.iterrows():
        city = row['City']
        country = row['Country']
        
        try:
            # Get coordinates
            coords = get_coordinates(city, country)
            if not coords:
                print(f"[{idx+1:2d}/{len(df)}] {city:<30} ✗ Coordinates not found")
                failed_cities.append(city)
                continue
            
            lat, lon = coords
            
            # Fetch historical data for 8 days
            sun_hours_total = 0
            days_collected = 0
            
            print(f"[{idx+1:2d}/{len(df)}] {city:<30} ", end='', flush=True)
            
            for day_offset in range(8):
                try:
                    # Create date string for this day (1 year ago)
                    target_date = one_year_ago + timedelta(days=day_offset)
                    date_str = target_date.strftime('%Y-%m-%d')
                    
                    # Call Daily Aggregation API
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
                    
                    # Extract cloud coverage at afternoon (noon) and calculate sunshine
                    if 'cloud_cover' in hist_data and 'afternoon' in hist_data['cloud_cover']:
                        clouds = hist_data['cloud_cover']['afternoon']
                        
                        # Estimate day length for the date (winter months ~10h, summer ~14h)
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
                        print('.', end='', flush=True)
                    
                    # Rate limiting
                    time.sleep(0.1)
                    
                except Exception as day_error:
                    print('x', end='', flush=True)
                    continue
            
            # Calculate average
            if days_collected >= 6:  # Need at least 6 of 8 days
                avg_sunshine = sun_hours_total / days_collected
                df.at[idx, 'Historical_Sunshine_Jan'] = round(avg_sunshine, 1)
                print(f" ✓ {avg_sunshine:.1f}h ({days_collected}/8 days)")
                updated_count += 1
            else:
                print(f" ⚠️  Insufficient data ({days_collected}/8 days)")
                failed_cities.append(city)
        
        except Exception as e:
            print(f" ✗ Error: {str(e)}")
            failed_cities.append(city)
            continue
    
    # Save updated Excel file
    if updated_count > 0:
        df.to_excel(CITIES_FILE, index=False, engine='openpyxl')
        
        print("\n" + "="*70)
        print(f"✅ COMPLETED - Updated {updated_count}/{len(df)} cities")
        print(f"📁 Saved to: {CITIES_FILE}")
        
        if failed_cities:
            print(f"\n⚠️  Failed cities ({len(failed_cities)}): {', '.join(failed_cities)}")
        
        print("="*70)
    else:
        print("\n❌ No cities were updated")

if __name__ == '__main__':
    main()
