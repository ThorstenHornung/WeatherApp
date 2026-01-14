# ☀️ Weather Forecast Automation

**Automatically generate weather forecast reports and upload to cloud storage**

## ⚡ Quick Start (3 Steps)

### 1. Install
```bash
pip install requests pandas
```

### 2. Configure
Open `weather_forecast_automation.py` and add your API key (free):
```python
OPENWEATHER_API_KEY = "your_key_here"
```
Get key at: https://openweathermap.org/api

### 3. Run
```bash
python weather_forecast_automation.py
```

Your HTML report is ready! 🎉

---

## 📦 What's Included

- **weather_forecast_automation.py** - Main script (does everything)
- **SETUP_INSTRUCTIONS.md** - Detailed setup guide with cloud uploads
- **requirements.txt** - Python dependencies
- **run_weather_report.bat** - Windows double-click launcher
- **run_weather_report.sh** - Linux/Mac launcher
- **cron_examples.txt** - Automated scheduling examples

---

## 🌟 Features

✅ Fetches live weather for 33 cities across Europe & North Africa
✅ Generates beautiful HTML report with weather icons
✅ 8-day detailed forecast for your location
✅ Compares current forecast vs 5-year historical averages
✅ Rankings by sunshine hours
✅ Optional: Auto-upload to Google Drive
✅ Optional: Auto-upload to GitHub
✅ Can be scheduled to run automatically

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
```python
YOUR_LOCATION = "Zahora"  # Edit line 31
```

### Add More Cities
```python
CITIES = [
    ('YourCity', 'XX'),  # Add to line 38+
    # ...
]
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

- Python 3.7+
- OpenWeatherMap API key (free, 1000 calls/day)
- Optional: Google Cloud account (for Drive)
- Optional: GitHub account (for repository)

---

## 📖 Documentation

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
