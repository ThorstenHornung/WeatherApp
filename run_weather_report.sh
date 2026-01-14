#!/bin/bash
echo "========================================"
echo "Weather Forecast Report Generator"
echo "========================================"
echo ""
echo "Choose mode:"
echo "1. Interactive Menu (default)"
echo "2. Auto-generate Report Only"
echo ""
read -p "Enter choice (1 or 2): " mode

if [ "$mode" = "2" ]; then
    python3 weather_forecast_automation.py --generate
else
    python3 weather_forecast_automation.py
fi

echo ""
echo "Press Enter to exit..."
read
