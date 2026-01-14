# 🌤️ Weather Forecast Automation Setup Guide

## 📋 Quick Start (5 minutes)

### Step 1: Install Dependencies
```bash
pip install requests pandas

# Optional: For Google Drive upload
pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client

# Optional: For GitHub upload
pip install PyGithub
```

### Step 2: Get OpenWeatherMap API Key (FREE)
1. Go to: https://openweathermap.org/api
2. Sign up for a free account
3. Go to "API Keys" section
4. Copy your API key

### Step 3: Configure the Script
Open `weather_forecast_automation.py` and edit:

```python
# Line 18: Add your API key
OPENWEATHER_API_KEY = "paste_your_key_here"

# Line 21: Change output filename if desired
OUTPUT_FILENAME = "WeatherForecast_Report.html"

# Line 24-25: Enable cloud uploads (optional)
UPLOAD_TO_GDRIVE = False  # Set to True to enable
UPLOAD_TO_GITHUB = False  # Set to True to enable
```

### Step 4: Run the Script
```bash
python weather_forecast_automation.py
```

Done! The HTML report will be saved in the same folder.

---

## ☁️ Google Drive Upload (Optional)

### One-time Setup:

1. **Create Google Cloud Project:**
   - Go to: https://console.cloud.google.com/
   - Create new project
   - Enable "Google Drive API"

2. **Create OAuth Credentials:**
   - Go to: APIs & Services → Credentials
   - Click "Create Credentials" → "OAuth client ID"
   - Application type: "Desktop app"
   - Download JSON file
   - Rename to `credentials.json`
   - Place in same folder as script

3. **Enable in Script:**
   ```python
   UPLOAD_TO_GDRIVE = True
   GDRIVE_FOLDER_ID = None  # Optional: specific folder ID
   ```

4. **First Run:**
   - Browser will open for authorization
   - Grant permissions
   - Token saved for future runs (no re-auth needed)

---

## 🐙 GitHub Upload (Optional)

### One-time Setup:

1. **Create Personal Access Token:**
   - Go to: https://github.com/settings/tokens
   - Generate new token (classic)
   - Select scope: `repo` (full control of private repositories)
   - Copy the token

2. **Configure in Script:**
   ```python
   UPLOAD_TO_GITHUB = True
   GITHUB_TOKEN = "paste_your_token_here"
   GITHUB_REPO = "weather-reports"  # Repository name
   ```

3. **Run:**
   - Script will auto-create repository if it doesn't exist
   - Uploads to `reports/` folder
   - Provides direct links to view

---

## ⏰ Automated Scheduling

### Linux / macOS (cron):

Edit crontab:
```bash
crontab -e
```

Add line to run daily at 8 AM:
```
0 8 * * * cd /path/to/script && /usr/bin/python3 weather_forecast_automation.py >> weather_log.txt 2>&1
```

### Windows (Task Scheduler):

1. Open Task Scheduler
2. Create Basic Task
3. Trigger: Daily at 8:00 AM
4. Action: Start a program
   - Program: `python`
   - Arguments: `C:\path\to\weather_forecast_automation.py`
   - Start in: `C:\path\to\`

---

## 🎯 Customization

### Change Your Location:
```python
YOUR_LOCATION = "Zahora"  # Change to your city
```

### Add/Remove Cities:
Edit the `CITIES` list around line 38:
```python
CITIES = [
    ('Huelva', 'ES'),
    ('Your City', 'XX'),
    # ... add more cities
]
```

### Adjust Historical Data:
Edit `HISTORICAL_SUNSHINE` dictionary (line 67) if you add new cities.

---

## 🔧 Troubleshooting

### "API key not valid"
- Check you copied the full key
- Activate the key on OpenWeatherMap website
- Wait 10 minutes after creating new key

### "No module named 'requests'"
```bash
pip install requests pandas
```

### Google Drive "credentials.json not found"
- Download OAuth credentials from Google Cloud Console
- Rename file to exactly `credentials.json`
- Place in same folder as script

### GitHub "Bad credentials"
- Regenerate token with `repo` scope
- Make sure no spaces when pasting token

---

## 📊 Output

The script generates:
- ✅ HTML file with complete forecast data
- ✅ 8-day detailed forecast for your location
- ✅ Comparison table for all 33 cities
- ✅ Weather icons and rankings
- ✅ Historical sunshine averages

Files created:
- `WeatherForecast_Report.html` - Main report
- `weather_log.txt` - Execution log (if scheduled)
- `token.pickle` - Google Drive auth (if used)

---

## 💡 Tips

1. **Run manually first** before setting up scheduling
2. **Check API limits**: Free tier = 1,000 calls/day (this script uses ~66 calls)
3. **Backup credentials**: Keep `credentials.json` and tokens secure
4. **Test uploads** before automating
5. **Monitor logs** if running on schedule

---

## 🆘 Support

- OpenWeatherMap API: https://openweathermap.org/api
- Google Drive API: https://developers.google.com/drive
- GitHub API: https://docs.github.com/en/rest

Enjoy your automated weather reports! ☀️
