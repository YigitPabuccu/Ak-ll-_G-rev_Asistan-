import os
import requests
from dotenv import load_dotenv

load_dotenv()

anahtar = os.getenv("OPENWEATHER_API_KEY")

adres = "https://api.openweathermap.org/data/2.5/weather"
parametreler = {"q": "Ankara", "appid": anahtar, "units": "metric", "lang": "tr"}

yanit = requests.get(adres, params=parametreler)
veri = yanit.json()

print(veri)
print(veri["main"]["temp"])
print(veri["weather"][0]["description"])