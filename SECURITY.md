# 🔐 Security Guide - Protecting Your API Key

## ⚠️ IMPORTANT: Your API key has been exposed in Git history

Since the API key `ba3c45f2c719759f9d4ed60f5d21964a` was committed to GitHub, you **MUST** take these steps:

### 1. Rotate Your API Key (CRITICAL - Do This First!)

1. Go to https://openweathermap.org/api_keys
2. Log into your account
3. **Delete the old key:** `ba3c45f2c719759f9d4ed60f5d21964a`
4. **Create a new key**
5. Copy the new key

### 2. Configure Your New API Key Securely

#### Option A: Using .env file (Recommended)

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and add your NEW key:
   ```
   OPENWEATHER_API_KEY=your_new_key_here
   ```

3. The `.env` file is in `.gitignore` and won't be committed

#### Option B: Using Environment Variable

**Windows:**
```cmd
set OPENWEATHER_API_KEY=your_new_key_here
```

**Windows (Permanent):**
```cmd
setx OPENWEATHER_API_KEY "your_new_key_here"
```

**Linux/Mac:**
```bash
export OPENWEATHER_API_KEY=your_new_key_here
```

### 3. Update the Standalone Executable

Since `WeatherForecast.exe` has the old key embedded, you need to rebuild it:

```bash
# After setting up .env with new key
pyinstaller --onefile --name WeatherForecast --add-data "cities.xlsx;." weather_forecast_automation.py
```

Or delete the `dist` folder from Git since it contains the old key:
```bash
git rm -r dist
git commit -m "Remove dist folder with embedded API key"
git push
```

### 4. Clean Git History (Advanced)

To completely remove the API key from Git history, use BFG Repo Cleaner:

```bash
# Install BFG
# Download from: https://rtyley.github.io/bfg-repo-cleaner/

# Replace the API key in all commits
bfg --replace-text passwords.txt

# passwords.txt contains:
# ba3c45f2c719759f9d4ed60f5d21964a==>REMOVED

# Force push (WARNING: This rewrites history!)
git reflog expire --expire=now --all
git gc --prune=now --aggressive
git push --force
```

⚠️ **Warning:** Force pushing rewrites history and may break clones. Coordinate with any collaborators first.

### 5. Best Practices Going Forward

✅ **DO:**
- Use `.env` files for secrets (already in `.gitignore`)
- Use environment variables
- Check for secrets before committing: `git diff --cached`
- Use `git-secrets` tool to scan for leaked credentials
- Keep test files in `.gitignore` or use placeholder keys

❌ **DON'T:**
- Hard-code API keys in source files
- Commit `.env` files
- Share API keys in documentation
- Push `dist` folders with embedded keys
- Store keys in Excel files that get committed

### 6. Verify Current Status

Check what's exposed:
```bash
git log -p --all | grep -i "ba3c45f2c719759f9d4ed60f5d21964a"
```

### 7. GitHub Secret Scanning

GitHub may have already detected this and sent you an alert. Check:
- https://github.com/ThorstenHornung/WeatherApp/security

If you see an alert, follow GitHub's remediation steps.

---

## Testing After Key Rotation

1. Update `.env` with new key
2. Run the script:
   ```bash
   python weather_forecast_automation.py
   ```
3. Verify it fetches weather data successfully
4. The old key should stop working once deleted from OpenWeather

---

## Emergency Contact

If you notice unauthorized API usage:
1. Immediately delete the key at https://openweathermap.org/api_keys
2. Check your OpenWeather usage dashboard
3. Create a new key
4. Update your `.env` file

---

## Files Updated for Security

✅ `weather_forecast_automation.py` - Now reads from `.env` or environment
✅ `.env.example` - Template for API key configuration
✅ `.gitignore` - Excludes `.env` and sensitive files
✅ This guide - Complete security instructions

🔄 **Next Steps:**
1. ✅ Rotate API key (delete old, create new)
2. ✅ Update `.env` with new key
3. ✅ Test the script
4. ✅ Consider cleaning Git history (optional but recommended)
5. ✅ Rebuild `WeatherForecast.exe` if needed
