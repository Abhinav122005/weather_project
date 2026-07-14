from django.shortcuts import render
import requests
from django.conf import settings
 

def home(request):
    weather_data = None

    if request.method == "POST":
        city = request.POST.get("city")

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={settings.API_KEY}&units=metric"

        # response = requests.get(url)
        # data = response.json()
        response = requests.get(url)

        print(response.url)          
        print(response.status_code) 

        data = response.json()
        print(data)

        if response.status_code == 200:
            weather_data = {
                "city": data["name"],
                "country": data["sys"]["country"],
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "pressure": data["main"]["pressure"],
                "wind": data["wind"]["speed"],
                "condition": data["weather"][0]["main"],
                "description": data["weather"][0]["description"].title(),
                "icon": data["weather"][0]["icon"],
            }
        else:
            weather_data = {
                "error": data.get("message", "Something went wrong")
            }

    return render(request, "weather.html", {"weather": weather_data})