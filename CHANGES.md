# Weather Forecast Automation - Enhancement Summary

## Changes Made

### ✅ 1. Excel-Based City Management
- **New file:** `cities.xlsx` - Stores all cities, countries, and historical sunshine data
- Cities can now be easily edited directly in Excel
- Script automatically creates the file with default cities if missing

### ✅ 2. Interactive Terminal UI
Run the script without arguments to get a user-friendly menu:
```
☀️  WEATHER FORECAST AUTOMATION - MAIN MENU
══════════════════════════════════════════════════════════════════════

1. Generate HTML weather report (fetch data from OpenWeather)
2. Update current location
3. List all cities
4. Add city to list
5. Remove city from list
6. Exit
```

### ✅ 3. Command-Line Interface (CLI)
Perfect for automation and scripting:
- `--generate` - Generate HTML report
- `--list` - List all cities
- `--add CITY COUNTRY SUNSHINE` - Add new city
- `--remove CITY [COUNTRY]` - Remove city
- `--location CITY` - Update your location

### ✅ 4. Automatic Coordinate Lookup
- When adding cities or updating location, coordinates are automatically fetched
- Uses OpenWeather Geocoding API
- Handles multiple matches (lets you choose the correct one)
- Verifies city exists before adding

### ✅ 5. City Management Functions
**New functions added:**
- `load_cities_from_excel()` - Loads cities from Excel file
- `create_default_cities_file()` - Creates cities.xlsx with default data
- `get_coordinates(city, country)` - Fetches coordinates from OpenWeather API
- `list_cities()` - Displays all cities in a formatted table
- `add_city(city, country, sunshine)` - Adds city with coordinate verification
- `remove_city(city, country)` - Removes city from database
- `update_location(new_location)` - Updates YOUR_LOCATION variable

### ✅ 6. Updated Dependencies
- Added `openpyxl>=3.1.0` to requirements.txt for Excel file support

### ✅ 7. Enhanced Documentation
- **README.md** - Updated with new features and usage examples
- **USAGE_GUIDE.md** - NEW: Comprehensive guide for all features
- **run_weather_report.bat** - Updated with mode selection

---

## Usage Examples

### Option 1: Generate Updated HTML (Menu)
1. Run: `python weather_forecast_automation.py`
2. Select option: `1`
3. HTML report created: `WeatherForecast_Report.html`

### Option 1: Generate Updated HTML (CLI)
```bash
python weather_forecast_automation.py --generate
```

### Option 2: Update Current Location
**Interactive:**
1. Run: `python weather_forecast_automation.py`
2. Select option: `2`
3. Enter city name and country
4. Choose from coordinate matches

**Command-line:**
```bash
python weather_forecast_automation.py --location "Tarifa"
```

### Option 3: List Current Cities
**Interactive:**
1. Run: `python weather_forecast_automation.py`
2. Select option: `3`

**Command-line:**
```bash
python weather_forecast_automation.py --list
```

### Option 4: Add City to List
**Interactive:**
1. Run: `python weather_forecast_automation.py`
2. Select option: `4`
3. Enter city, country, and historical sunshine hours
4. Choose from coordinate matches if multiple found

**Command-line:**
```bash
python weather_forecast_automation.py --add "Valencia" "ES" 5.8
```

**Direct Excel editing:**
1. Open `cities.xlsx` in Excel
2. Add new row with: City, Country, Historical_Sunshine_Jan
3. Save file

### Option 5: Remove City from List
**Interactive:**
1. Run: `python weather_forecast_automation.py`
2. Select option: `5`
3. Enter city name (and optional country)
4. Confirm removal

**Command-line:**
```bash
python weather_forecast_automation.py --remove "Valencia" "ES"
```

**Direct Excel editing:**
1. Open `cities.xlsx` in Excel
2. Delete the row
3. Save file

---

## Benefits

1. **Easy City Management:** Edit cities in Excel or use interactive/CLI tools
2. **Coordinate Verification:** Automatic lookup ensures valid locations
3. **Flexible Usage:** Interactive menu for manual use, CLI for automation
4. **No Code Editing Required:** Manage cities without touching Python code
5. **Backward Compatible:** Existing configurations still work

---

## Files Modified

- ✏️ `weather_forecast_automation.py` - Added UI, CLI, and city management
- ✏️ `requirements.txt` - Added openpyxl dependency
- ✏️ `README.md` - Updated documentation
- ✏️ `run_weather_report.bat` - Added mode selection
- ➕ `cities.xlsx` - NEW: City database (created on first run)
- ➕ `USAGE_GUIDE.md` - NEW: Comprehensive usage guide
- ➕ `create_cities_excel.py` - NEW: Helper script to create cities.xlsx

---

## Getting Started

### First Time Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set your API key in `weather_forecast_automation.py`:
   ```python
   OPENWEATHER_API_KEY = "your_key_here"
   ```

3. Run the script:
   ```bash
   python weather_forecast_automation.py
   ```

4. Choose your option from the menu!

### For Automation
Use command-line mode:
```bash
python weather_forecast_automation.py --generate
```

Schedule this command in:
- **Windows:** Task Scheduler
- **Linux/Mac:** Cron

---

## Technical Notes

- Excel file uses openpyxl engine
- Coordinate lookup uses OpenWeather Geocoding API (separate from forecast API)
- All city data stored in `cities.xlsx` - easy to backup/share
- Historical sunshine data is editable in Excel
- Script creates default `cities.xlsx` if missing

---

## Next Steps

1. **Test the interactive menu:** Run without arguments
2. **Add your favorite cities:** Use option 4 or edit Excel
3. **Set your location:** Use option 2
4. **Generate your first report:** Use option 1
5. **Set up automation:** Use `--generate` in scheduler

---

Enjoy your enhanced weather forecast automation! ☀️
