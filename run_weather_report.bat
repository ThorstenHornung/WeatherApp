@echo off
echo ========================================
echo Weather Forecast Report Generator
echo ========================================
echo.
echo Choose mode:
echo 1. Interactive Menu (default)
echo 2. Auto-generate Report Only
echo.
set /p mode="Enter choice (1 or 2): "

if "%mode%"=="2" (
    py weather_forecast_automation.py --generate
) else (
    py weather_forecast_automation.py
)

echo.
echo Press any key to exit...
pause > nul
