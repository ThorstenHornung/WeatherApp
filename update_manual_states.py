"""
Add State/Region information for cities where OpenWeather doesn't provide it
Based on general geographic knowledge
"""
import pandas as pd

CITIES_FILE = 'cities.xlsx'

# State/Region mappings based on general knowledge
STATE_MAPPINGS = {
    # Canary Islands (Spain)
    'Las Palmas': ('ES', 'Canary Islands'),
    'Los Cristianos': ('ES', 'Canary Islands'),
    'San Sebastian de la Gomera': ('ES', 'Canary Islands'),
    'Valverde': ('ES', 'Canary Islands'),
    'Santa Cruz de la Palma': ('ES', 'Canary Islands'),
    'Arrecife': ('ES', 'Canary Islands'),
    'Puerto del Rosario': ('ES', 'Canary Islands'),
    
    # Portugal - Algarve region
    'Sagres': ('PT', 'Algarve'),
    'Portimão': ('PT', 'Algarve'),
    'Tavira': ('PT', 'Algarve'),
    'Faro': ('PT', 'Algarve'),
    
    # Morocco - Regions
    'Tangier': ('MA', 'Tanger-Tetouan-Al Hoceima'),
    'Casablanca': ('MA', 'Casablanca-Settat'),
    'Rabat': ('MA', 'Rabat-Salé-Kénitra'),
    'Essaouira': ('MA', 'Marrakesh-Safi'),
    'Safi': ('MA', 'Marrakesh-Safi'),
    'Agadir': ('MA', 'Souss-Massa'),
    'Marrakech': ('MA', 'Marrakesh-Safi'),
}

def main():
    print("="*70)
    print("🗺️  UPDATING STATE/REGION INFORMATION")
    print("="*70)
    
    # Load Excel file
    df = pd.read_excel(CITIES_FILE, engine='openpyxl')
    
    print(f"\n📋 Processing {len(df)} cities...\n")
    
    updated_count = 0
    for idx, row in df.iterrows():
        city = row['City']
        country = row['Country']
        current_state = row['State']
        
        # Check if we have a manual mapping for this city
        if city in STATE_MAPPINGS:
            expected_country, new_state = STATE_MAPPINGS[city]
            
            # Verify country matches
            if country == expected_country:
                # Only update if current state is empty or "-"
                if pd.isna(current_state) or current_state == '' or current_state == '-':
                    df.at[idx, 'State'] = new_state
                    print(f"✓ {city:<35} {country:<4} → {new_state}")
                    updated_count += 1
                else:
                    print(f"  {city:<35} {country:<4} → {current_state} (already set)")
            else:
                print(f"⚠️  {city} country mismatch: expected {expected_country}, got {country}")
        else:
            # City not in manual mappings
            if pd.notna(current_state) and current_state != '' and current_state != '-':
                print(f"  {city:<35} {country:<4} → {current_state}")
            else:
                print(f"  {city:<35} {country:<4} → (no mapping)")
    
    # Save updated Excel file
    df.to_excel(CITIES_FILE, index=False, engine='openpyxl')
    
    print("\n" + "="*70)
    print(f"✅ COMPLETED - Updated {updated_count} cities")
    print(f"📁 Saved to: {CITIES_FILE}")
    print("="*70)

if __name__ == '__main__':
    main()
