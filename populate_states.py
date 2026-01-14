"""
One-time script to populate State column for all existing cities
"""
import pandas as pd
import requests
import time

CITIES_FILE = 'cities.xlsx'
API_KEY = 'ba3c45f2c719759f9d4ed60f5d21964a'

def get_state_for_city(city, country):
    """Get state/region from OpenWeather Geocoding API"""
    url = f"http://api.openweathermap.org/geo/1.0/direct"
    params = {
        'q': f"{city},{country}",
        'limit': 1,
        'appid': API_KEY
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data and len(data) > 0:
            return data[0].get('state', '')
        return ''
    except Exception as e:
        print(f"  ⚠️  Error fetching state for {city}: {e}")
        return ''

def main():
    print("="*70)
    print("🌍 POPULATING STATE COLUMN FOR ALL CITIES")
    print("="*70)
    
    # Load Excel file
    df = pd.read_excel(CITIES_FILE, engine='openpyxl')
    
    # Ensure State column exists
    if 'State' not in df.columns:
        df['State'] = ''
    
    print(f"\n📋 Processing {len(df)} cities...\n")
    
    updated_count = 0
    for idx, row in df.iterrows():
        city = row['City']
        country = row['Country']
        current_state = row['State']
        
        # Skip if state already populated
        if pd.notna(current_state) and current_state != '' and current_state != '-':
            print(f"[{idx+1:2d}/{len(df)}] {city:<35} {country:<4} → {current_state} (already set)")
            continue
        
        # Fetch state from API
        print(f"[{idx+1:2d}/{len(df)}] {city:<35} {country:<4} → ", end='', flush=True)
        state = get_state_for_city(city, country)
        
        if state:
            df.at[idx, 'State'] = state
            print(f"✓ {state}")
            updated_count += 1
        else:
            df.at[idx, 'State'] = ''
            print("✓ (no state data)")
        
        # Rate limiting - be nice to the API
        time.sleep(0.3)
    
    # Save updated Excel file
    df.to_excel(CITIES_FILE, index=False, engine='openpyxl')
    
    print("\n" + "="*70)
    print(f"✅ COMPLETED - Updated {updated_count} cities")
    print(f"📁 Saved to: {CITIES_FILE}")
    print("="*70)

if __name__ == '__main__':
    main()
