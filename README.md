# ☀️ Weather Forecast Automation

**Automatically generate weather forecast reports and upload to cloud storage**

## ⚡ Quick Start (3 Steps)

### 1. Install
```bash
pip install -r requirements.txt
```
Or minimum:
```bash
pip install requests pandas openpyxl
```

### 2. Configure API Key (Securely!)
Create a `.env` file with your API key:
```bash
# Copy the example file
copy .env.example .env

# Edit .env and add your key:
OPENWEATHER_API_KEY=your_key_here
```
Get free API key at: https://openweathermap.org/api

**⚠️ Security:** Never commit your `.env` file! It's already in `.gitignore`.

### 3. Run
```bash
python weather_forecast_automation.py
```

Or with options:
```bash
python weather_forecast_automation.py --force  # Override 1000 API call/day limit
python weather_forecast_automation.py --help   # Show all options
```

---

## 📦 What's Included

- **weather_forecast_automation.py** - Main script with terminal UI
- **cities.xlsx** - City database (easy to edit in Excel)
- **SETUP_INSTRUCTIONS.md** - Detailed setup guide with cloud uploads
- **requirements.txt** - Python dependencies
- **run_weather_report.bat** - Windows double-click launcher
- **run_weather_report.sh** - Linux/Mac launcher
- **cron_examples.txt** - Automated scheduling examples

---

## 🌟 Features

✅ **Interactive Terminal UI** - Easy menu-driven interface  
✅ **Command-line options** - Perfect for automation  
✅ **Excel-based city management** - Edit cities.xlsx directly  
✅ **Automatic coordinate lookup** - Uses OpenWeather Geocoding API  
✅ **Automatic 3-day/5-year historical data** - Fetches historical sunshine averages with every run  
✅ **API budget tracking** - Monitors daily API usage (1000 free calls/day limit)  
✅ Fetches live weather for customizable cities
✅ Generates beautiful HTML report with weather icons
✅ 8-day detailed forecast for your location
✅ Compares current forecast vs 5-year historical averages
✅ Rankings by sunshine hours
✅ Optional: Auto-upload to Google Drive
✅ Optional: Auto-upload to GitHub
✅ Can be scheduled to run automatically

---

## 🖥️ Usage

### Interactive Menu
Simply run without arguments:
```bash
python weather_forecast_automation.py
```

**Menu Options:**
1. **Generate HTML report** - Fetch current data and create WeatherForecast_Report.html
2. **Update current location** - Change your location with coordinate lookup
3. **List all cities** - View all cities in cities.xlsx
4. **Add city** - Add new city with automatic coordinate verification
5. **Remove city** - Remove city from the list
6. **Exit** - Close the program

### Command-Line Options
Perfect for automation and scripts:

```bash
# Generate HTML weather report
python weather_forecast_automation.py --generate

# List all cities
python weather_forecast_automation.py --list

# Add a new city (city, country, historical sunshine hours)
python weather_forecast_automation.py --add "Barcelona" "ES" 5.5

# Remove a city
python weather_forecast_automation.py --remove "München" "DE"

# Update your location
python weather_forecast_automation.py --location "Faro"

# Combine multiple operations
python weather_forecast_automation.py --list --generate
```

---

## 📊 What You Get

**Section 1: Your Location** (Zahora by default)
- 8-day detailed forecast
- Daily sunshine hours with weather icons
- Temperatures (max/min)
- Precipitation

**Section 2: All Cities Comparison**
- 33 cities ranked by sunshine
- 3-day and 8-day forecasts
- Temperature averages
- Historical January sunshine data
- Your location highlighted in yellow

---

## ⚙️ Customization

### Change Your Location
**Option 1: Interactive menu**
```bash
python weather_forecast_automation.py
# Select option 2
```

**Option 2: Command line**
```bash
python weather_forecast_automation.py --location "YourCity"
```

**Option 3: Edit script**
```python
YOUR_LOCATION = "Zahora"  # Edit this line in the script
```

### Manage Cities

**Easy way - Edit Excel file:**
Open `cities.xlsx` in Excel and directly add/remove/modify cities.
Columns: City, Country, Historical_Sunshine_Jan

**Interactive way:**
``For Automated Reports (Command-Line Mode):**
```bash
# Generate report without interaction
python weather_forecast_automation.py --generate
```

**Linux/Mac:**
```bash
crontab -e
# Add: 0 8 * * * cd /path/to/script && python3 weather_forecast_automation.py --generate
```

**Windows:**
- Use Task Scheduler with: `python weather_forecast_automation.py --generate`
python weather_forecast_automation.py --add "Valencia" "ES" 6.0

# Remove a city
pyRequired packages: requests, pandas, openpyxl
- thon weather_forecast_automation.py --remove "Valencia" "ES"
```

### Enable Cloud Uploads
```python
UPLOAD_TO_GDRIVE = True   # Requires credentials.json
UPLOAD_TO_GITHUB = True   # Requires GitHub token
```
See `SETUP_INSTRUCTIONS.md` for detailed setup.

---

## 📅 Automated Scheduling

**Linux/Mac:**
```bash
crontab -e
# Add: 0 8 * * * cd /path/to/script && python3 weather_forecast_automation.py
```

**Windows:**
- Use Task Scheduler
- Or double-click `run_weather_report.bat`

See `cron_examples.txt` for more options.

---

## 🔧 Requirements
 or similar**
- Run: `pip install -r requirements.txt`
- Or: `pip install requests pandas openpyxl`

**"Cities file not found"**
- First run will automatically create cities.xlsx
- Or run: `python weather_forecast_automation.py --list`

**Script runs but no HTML**
- Check for errors in console output
- Verify API key is set correctly
- Try: `python weather_forecast_automation.py --generate`
---

## � Historical Data Updates

The script automatically updates historical sunshine data to match the current 8-day forecast period (requires OpenWeather pay-as-you-go subscription):

**Automatic updates:**
- Runs automatically when generating reports if 7+ days have passed since last update
- Fetches actual weather data from the same 8-day period, one year ago
- Updates all cities in cities.xlsx  
- Uses ~270 API calls (8 days × 34 cities)
- Takes 2-3 minutes to complete

**Manual update:**
```bash
python update_historical_manual.py
```

**Why this approach?**
- Provides relevant comparison: same dates = same seasonal conditions
- Budget-friendly: Updates weekly (~270 calls) vs. annually (~1000 calls)
- More current: Reflects recent yearly trends vs. multi-year averages

The historical data is stored in the `Historical_Sunshine_Jan` column in cities.xlsx and provides a direct comparison to current forecasts in the HTML reports.

---

## �📖 Documentation

- **Quick start:** This file
- **Full setup:** SETUP_INSTRUCTIONS.md
- **Scheduling:** cron_examples.txt

---

## 💡 Tips

1. Run manually first to verify everything works
2. The script uses ~66 API calls per run
3. Free OpenWeatherMap tier allows 1,000 calls/day
4. Schedule to run daily or weekly
5. Keep your API keys secure

---

## 🆘 Troubleshooting

**"API key not valid"**
- Wait 10 minutes after creating new key
- Check key is activated on OpenWeatherMap

**"No module named 'requests'"**
- Run: `pip install requests pandas`

**Script runs but no HTML**
- Check for errors in console output
- Verify API key is set correctly

More help in SETUP_INSTRUCTIONS.md

---

## 📝 License

Free to use and modify. No warranty provided.

---

**Enjoy your automated weather reports!** ☀️🌤️⛅☁️

Questions? Check SETUP_INSTRUCTIONS.md for detailed guides.
