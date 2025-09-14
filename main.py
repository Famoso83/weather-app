import requests

# Test API Key (Please replace with your own for production)
API_KEY = "YOUR_TEST_API_KEY"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric",
        "lang": "en"  # English language
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        main = data['main']
        weather = data['weather'][0]
        print(f"City: {city_name}")
        print(f"Temperature: {main['temp']}°C")
        print(f"Weather description: {weather['description']}")
    else:
        print("City not found or an error occurred!")









if __name__ == "__main__":
    city = input("Enter the name of the city: ")
    get_weather(city)
