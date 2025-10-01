weather_data = [
    {"date": "2024-05-01", "temperature": 25},
    {"date": "2024-05-02", "temperature": 22},
    {"date": "2024-05-03", "temperature": 20},
    {"date": "2024-05-04", "temperature": 18},
    {"date": "2024-05-05", "temperature": 20},
]

def get_weather_description(temperature):
    if temperature > 25:
        return "Hot"
    elif temperature > 15:
        return "Mild"
    else:
        return "Cold"

def display_weather_forecast(weather_data):
    print("===== Weather Forecast =====")
    for day in weather_data:
        date = day["date"]
        temperature = day["temperature"]
        description = get_weather_description(temperature)
        print(f"Date: {date}, Temperature: {temperature}°C, Description: {description}")

def main():
    display_weather_forecast(weather_data)

if __name__ == "__main__":
    main()
