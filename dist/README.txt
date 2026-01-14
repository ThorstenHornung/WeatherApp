Weather Forecast Automation - Standalone Executable
=====================================================

This folder contains everything you need to run the weather forecast automation on any Windows machine.

FILES INCLUDED:
- WeatherForecast.exe : The standalone executable (no Python required!)
- cities.xlsx         : City list with coordinates and state data
- api_usage.json      : (created automatically) Tracks daily API call count

REQUIREMENTS:
- Windows operating system
- Internet connection (to fetch weather data from OpenWeatherMap API)
- Valid OpenWeatherMap API key (already embedded in the executable)

HOW TO USE:
1. Double-click WeatherForecast.exe to generate the weather report
   - Creates weather_report.html in the same folder
   - Tracks API usage and stops if approaching 1000 calls/day limit

2. Or run from command line with options:
   - WeatherForecast.exe          : Normal run (respects 1000 call/day limit)
   - WeatherForecast.exe --force  : Force run (bypasses the API limit)
   - WeatherForecast.exe --help   : Show all available options

API USAGE:
- The script automatically fetches both forecast data and 3-day/5-year historical sunshine averages
- Each full run uses ~544 API calls (34 cities × 16 calls each)
- Daily limit: 1000 API calls (resets at midnight UTC)
- api_usage.json tracks your daily usage

CUSTOMIZATION:
- Edit cities.xlsx to add/remove cities
- Required columns: City, Country, State, Historical_Sunshine_Jan, Current_Location
- Save and run WeatherForecast.exe to generate updated report

OUTPUT:
- weather_report.html : Interactive HTML report with sunshine forecasts and rankings
- Opens automatically in your default browser after generation

NOTES:
- First run creates api_usage.json file
- Historical data is calculated as 3-day average from 5 years (2021-2025)
- Sunshine hours are estimated from cloud coverage and day length
- Your location (Zahora) is highlighted in yellow in the report

For support or questions, refer to the project documentation.
