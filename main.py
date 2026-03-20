import requests
import pandas as pd
from datetime import datetime
cities = {
    "Delhi": (28.61, 77.20),
    "Mumbai": (19.07, 72.87),
    "Chennai": (13.08, 80.27)
}

all_data = []

for city, (lat, lon) in cities.items():
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        
        response = requests.get(url)
        data = response.json()
        
        weather = data["current_weather"]
        weather["city"] = city
        weather["timestamp"] = datetime.now()
        
        all_data.append(weather)
    
    except Exception as e:
        print(f"Error fetching data for {city}: {e}")
df = pd.DataFrame(all_data)
df = df[["city", "temperature", "windspeed", "winddirection", "timestamp"]]

print("Weather Data:")
print(df)
df.to_csv("weather_data.csv", index=False)

print("\nSaved to weather_data.csv")