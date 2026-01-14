# Release Notes - Automatic Historical Data Integration

## Version 2.0 - January 14, 2026

### 🎉 Major Features Added

#### Automatic Historical Data Fetching
- **3-day/5-year historical sunshine averages** now fetched automatically with every run
- Fetches 3 consecutive days from each of the past 5 years (2021-2025)
- Provides 15 data points per city for reliable historical average
- No manual updates needed - stays current with every forecast run

#### API Budget Tracking & Safety
- **Daily API usage monitoring** via `api_usage.json`
- **1000 call/day limit protection** - script stops before exceeding free tier
- **--force flag** to override limit when needed
- **Real-time usage display**: "📊 API calls today: X/1000"
- Automatic daily reset at midnight UTC

#### Standalone Executable
- **WeatherForecast.exe** - Windows executable (no Python required)
- Built with PyInstaller for easy deployment
- Complete `dist` folder with all runtime files
- Ready to run on any Windows machine

### 📊 API Usage Details

**Per Run (34 cities):**
- Forecast calls: 34 × 1 = 34 calls
- Historical calls: 34 × 15 = 510 calls  
- **Total: ~544 API calls per run**

**Daily Budget:**
- Free tier limit: 1000 calls/day (One Call by Call subscription)
- Headroom: ~456 calls (1.8 runs per day possible)

### 🔧 Technical Changes

**Modified Files:**
- `weather_forecast_automation.py` - Added API tracking, historical fetching, argparse
- `README.md` - Updated documentation for new features
- HTML template - Changed "Hist Sun" to "Hist 3d" with updated legend

**New Files:**
- `dist/WeatherForecast.exe` - Standalone executable
- `dist/README.txt` - Usage instructions for executable
- `api_usage.json` - Created automatically, tracks daily usage
- Multiple test scripts for API endpoint research

**API Endpoints Used:**
- OpenWeather Geocoding API - City coordinates
- One Call API 3.0 - 8-day forecast
- Daily Aggregation API - Historical daily summaries

### 🎯 Usage

**Normal run (respects 1000 call limit):**
```bash
python weather_forecast_automation.py
```

**Force run (override limit):**
```bash
python weather_forecast_automation.py --force
```

**Show help:**
```bash
python weather_forecast_automation.py --help
```

**Standalone executable:**
```
dist\WeatherForecast.exe
```

### 📈 Benefits

1. **No manual updates** - Historical data refreshes automatically
2. **Reliable averages** - 5-year span smooths out anomalies
3. **Relevant context** - 3-day window matches forecast focus
4. **Budget-friendly** - Well within free tier (1.8 runs/day possible)
5. **Safe operations** - Automatic limit checks prevent overages
6. **Easy deployment** - Standalone .exe for non-technical users

### 🔄 Backward Compatibility

- Existing `cities.xlsx` files work without modification
- Historical data column remains `Historical_Sunshine_Jan` (despite new calculation method)
- Previous static historical values replaced with dynamic fetch
- All existing command-line options still supported

### 📦 Deployment Package

The `dist` folder contains everything needed for deployment:
- WeatherForecast.exe (11.5 MB)
- cities.xlsx (city database)
- README.txt (instructions)

Just copy the folder to any Windows machine - no installation required!

### 🐛 Known Issues

None at this time.

### 📝 Notes

- First run creates `api_usage.json` in the working directory
- API usage counter resets daily at midnight UTC
- Historical data reflects actual weather from past 5 years
- Sunshine calculations based on cloud coverage and day length estimation
