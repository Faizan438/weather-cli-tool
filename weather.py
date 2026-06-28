import requests

cities = {
    "lahore": (31.58, 74.33),
    "karachi": (24.86, 67.01),
    "islamabad": (33.68, 73.05),
    "jhang": (31.27, 72.32)
}

city = input("Kis city ka weather chahiye? ").lower()

if city in cities:
    lat, lon = cities[city]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        temperature = data["current_weather"]["temperature"]
        print(f"{city.title()} ka temperature: {temperature}°C")
    except requests.exceptions.RequestException:
        print("Internet ya server mein masla hai, dobara try karo.")
else:
    print("Yeh city list mein nahi hai!")