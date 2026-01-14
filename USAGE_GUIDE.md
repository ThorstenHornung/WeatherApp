# Weather Forecast Automation - Usage Guide

## Quick Reference

### Running the Script

#### Interactive Menu (Recommended for Manual Use)
```bash
python weather_forecast_automation.py
```

#### Command-Line Mode (For Automation)
```bash
python weather_forecast_automation.py --generate
```

---

## Menu Options Explained

### 1. Generate HTML Weather Report
- Fetches current weather data from OpenWeather API
- Processes all cities in cities.xlsx
- Creates/updates WeatherForecast_Report.html in the local folder
- Shows your location's 8-day detailed forecast
- Compares all cities with rankings

**When to use:** When you want fresh weather data

---

### 2. Update Current Location
- Allows you to change YOUR_LOCATION variable
- Automatically looks up coordinates using OpenWeather Geocoding API
- Shows multiple options if city name is ambiguous
- Verifies location exists before setting

**Example Flow:**
```
Enter city name: Faro
Enter country code: PT
Found 2 location(s):
  1. Faro, PT (Lat: 37.0194, Lon: -7.9322)
  2. Faro, PT (Lat: 39.5042, Lon: -8.8788)
Select location (1-2): 1
✅ Location updated to: Faro
```

**Note:** For permanent change, edit YOUR_LOCATION in the script

---

### 3. List Current Cities
- Displays all cities from cities.xlsx
- Shows: City name, Country code, Historical sunshine hours
- Useful to see what's currently monitored

**Example Output:**
```
#    City                          Country  Hist. Sun (h)
1    Huelva                        ES       5.2
2    Cádiz                         ES       4.8
3    Zahora                        ES       4.9
...
```

---

### 4. Add City to List
- Interactive process to add new cities
- Automatic coordinate lookup and verification
- Handles multiple matches (lets you choose correct one)
- Updates cities.xlsx immediately

**Example Flow:**
```
Enter city name: Valencia
Enter country code: ES
Enter historical sunshine hours for January: 5.8

🔍 Looking up coordinates for Valencia, ES...
Found 3 location(s):
  1. Valencia, ES (Lat: 39.4699, Lon: -0.3763)
     State: Valencia
  2. Valencia, ES (Lat: 42.7686, Lon: -6.9744)
     State: Castile and León
  3. Valencia de Alcántara, ES (Lat: 39.4130, Lon: -7.2458)
     State: Extremadura
Select location (1-3): 1
✅ Added Valencia, ES (Lat: 39.4699, Lon: -0.3763)
```

---

### 5. Remove City from List
- Shows current city list first
- Lets you specify city to remove
- Optional: specify country code for precision
- Asks for confirmation before removing
- Updates cities.xlsx immediately

**Example:**
```
Enter city name to remove: München
Enter country code (optional): DE
⚠️  Are you sure you want to remove 'München'? (yes/no): yes
✅ Removed München, DE
```

---

## Command-Line Options

### Generate Report
```bash
python weather_forecast_automation.py --generate
```
Generates HTML report without any interaction. Perfect for scheduled tasks.

### List Cities
```bash
python weather_forecast_automation.py --list
```
Shows all cities in database.

### Add City
```bash
python weather_forecast_automation.py --add "CityName" "CountryCode" HistoricalSunshine
```
Example:
```bash
python weather_forecast_automation.py --add "Barcelona" "ES" 5.5
```

### Remove City
```bash
python weather_forecast_automation.py --remove "CityName" "CountryCode"
```
Or just:
```bash
python weather_forecast_automation.py --remove "CityName"
```
Example:
```bash
python weather_forecast_automation.py --remove "Barcelona" "ES"
```

### Update Location
```bash
python weather_forecast_automation.py --location "CityName"
```
Example:
```bash
python weather_forecast_automation.py --location "Tarifa"
```

### Combine Operations
```bash
python weather_forecast_automation.py --list --generate
python weather_forecast_automation.py --add "Porto" "PT" 4.5 --generate
```

---

## Managing Cities via Excel

### Direct Editing
1. Open `cities.xlsx` in Excel
2. Edit/add/remove rows as needed
3. Save the file
4. Run the script

### Excel File Structure
| City | Country | Historical_Sunshine_Jan |
|------|---------|------------------------|
| Huelva | ES | 5.2 |
| Cádiz | ES | 4.8 |
| ... | ... | ... |

**Columns:**
- **City:** City name (must match OpenWeather database)
- **Country:** ISO 3166-1 alpha-2 country code (ES, PT, FR, etc.)
- **Historical_Sunshine_Jan:** Historical average sunshine hours for January (decimal)

**Tips:**
- Use exact spelling from OpenWeather
- For best results, test city with "Add City" menu first
- Country codes: ES (Spain), PT (Portugal), FR (France), IT (Italy), MA (Morocco), DE (Germany)

---

## Coordinate Lookup Details

The script uses OpenWeather Geocoding API to find coordinates:
- Searches by city name and country code
- Returns up to 5 matches
- Shows latitude, longitude, and state/region if available
- Lets you choose the correct location if multiple matches

**Common Country Codes:**
- ES: Spain
- PT: Portugal
- FR: France
- IT: Italy
- MA: Morocco
- DE: Germany
- GB: United Kingdom

---

## Output Files

### WeatherForecast_Report.html
- Generated each time you run option 1 or `--generate`
- Overwrites previous version
- Contains:
  - Section 1: Your location's 8-day detailed forecast
  - Section 2: All cities comparison table with rankings
  - Weather icons, temperatures, sunshine hours
  - Historical comparison data

### cities.xlsx
- Database of cities to monitor
- Updated when you add/remove cities
- Can be edited directly in Excel
- Automatically created with defaults if missing

---

## Tips & Best Practices

1. **Test cities interactively first:** Use menu option 4 to add cities - it verifies coordinates
2. **Keep historical sunshine data realistic:** Typical range 1-8 hours/day for January
3. **Use --generate for automation:** Silent operation, perfect for cron jobs or Task Scheduler
4. **Backup cities.xlsx:** Before major changes
5. **API limits:** Free tier = 1000 calls/day, each report uses ~66 calls (for 33 cities)
6. **Schedule wisely:** Once or twice daily is plenty for weather updates

---

## Troubleshooting

**City not found**
- Check spelling
- Try adding country code
- Some small cities may not be in OpenWeather database
- Try nearby larger city

**Multiple matches**
- Common for cities with same name
- Check state/region information
- Select the correct one from the list

**Excel file errors**
- Ensure openpyxl is installed: `pip install openpyxl`
- Check Excel file isn't open in another program
- Delete cities.xlsx to regenerate defaults

**Coordinates seem wrong**
- Always verify the lat/lon when adding cities
- Use option 2 to update your location with coordinate verification

---

## Examples

### Daily Automated Report (Windows Task Scheduler)
```batch
python C:\path\to\weather_forecast_automation.py --generate
```
Schedule: Daily at 8:00 AM

### Weekly City Management
```bash
# Monday: Check cities
python weather_forecast_automation.py --list

# Add new city
python weather_forecast_automation.py --add "Lisbon" "PT" 5.8

# Generate report
python weather_forecast_automation.py --generate
```

### Quick Location Change
```bash
# Change location and generate
python weather_forecast_automation.py --location "Faro"
python weather_forecast_automation.py --generate
```

---

## Support

For detailed setup including cloud uploads, see `SETUP_INSTRUCTIONS.md`

For quick start, see `README.md`
