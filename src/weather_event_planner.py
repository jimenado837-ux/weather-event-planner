# Sample forecast data (mocked)
sample_data = [
    {"dt_txt": "2025-08-24 09:00:00", "temp": 20, "description": "clear sky"},
    {"dt_txt": "2025-08-24 12:00:00", "temp": 28, "description": "partly cloudy"},
    {"dt_txt": "2025-08-24 15:00:00", "temp": 22, "description": "clear sky"},
    {"dt_txt": "2025-08-24 18:00:00", "temp": 14, "description": "rain"},
]

def check_forecasts(forecasts):
    for entry in forecasts:
        dt = entry["dt_txt"]
        temp = entry["temp"]
        desc = entry["description"]
        is_good = 15 <= temp <= 25 and "clear" in desc.lower()
        status = "✅ Good for outdoor" if is_good else "❌ Not ideal"
        print(f"{dt} - {desc}, Temp: {temp}°C {status}")

if __name__ == "__main__":
    check_forecasts(sample_data)
