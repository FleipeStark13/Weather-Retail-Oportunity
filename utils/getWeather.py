import requests
from dotenv import load_dotenv
import os
import json
def GetWeather():
    load_dotenv()
    API_KEY=os.getenv("API_KEY")
    LAT, LON =(-23.1626556, -47.7433878)
    
    response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?lat={LAT}&lon={LON}&appid={API_KEY}&units=metric")
    
    if response.status_code == 200:
        weather = response.json()['main']
        temp = weather["temp"]
        temp_max = weather["temp_max"]
        temp_min = weather["temp_min"]
        
        return temp, temp_max, temp_min
    else:
        print("Cant get the response! Please try again later")
        return False