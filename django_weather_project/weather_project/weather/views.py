import requests
from django.conf import settings
from django.shortcuts import render

# OpenWeatherMap "Current Weather Data" endpoint - FREE tier
# Docs: https://openweathermap.org/current
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def index(request):
    context = {}

    if request.method == 'POST':
        city = request.POST.get('city', '').strip()
        context['city_searched'] = city

        if not city:
            context['error'] = "Please enter a city name."
            return render(request, 'weather/index.html', context)

        api_key = settings.OPENWEATHER_API_KEY
        if not api_key or api_key == 'PASTE_YOUR_API_KEY_HERE':
            context['error'] = (
                "No API key configured. Please add your free OpenWeatherMap "
                "API key in weather_project/settings.py or as the "
                "OPENWEATHER_API_KEY environment variable."
            )
            return render(request, 'weather/index.html', context)

        params = {
            'q': city,
            'appid': api_key,
            'units': 'metric',  # Celsius
        }

        try:
            response = requests.get(BASE_URL, params=params, timeout=10)
            data = response.json()

            if response.status_code == 200:
                context['weather'] = {
                    'city': data.get('name'),
                    'country': data['sys'].get('country'),
                    'temperature': data['main'].get('temp'),
                    'feels_like': data['main'].get('feels_like'),
                    'humidity': data['main'].get('humidity'),
                    'pressure': data['main'].get('pressure'),
                    'wind_speed': data['wind'].get('speed'),
                    'description': data['weather'][0].get('description', '').title(),
                    'icon': data['weather'][0].get('icon'),
                    'icon_url': f"https://openweathermap.org/img/wn/{data['weather'][0].get('icon')}@2x.png",
                }
            elif response.status_code == 404:
                context['error'] = f"City '{city}' not found. Please check the spelling."
            elif response.status_code == 401:
                context['error'] = "Invalid API key. Please check your OpenWeatherMap API key."
            else:
                context['error'] = data.get('message', 'Something went wrong while fetching weather data.')

        except requests.exceptions.RequestException:
            context['error'] = "Could not connect to the weather service. Please check your internet connection."

    return render(request, 'weather/index.html', context)
