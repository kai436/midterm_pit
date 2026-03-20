import requests

def get_unified_data(location_query):
    # API 1: RestCountries
    country_url = f"https://restcountries.com/v3.1/name/{location_query}"
    c_res = requests.get(country_url)
    
    if c_res.status_code == 200:
        country_json = c_res.json()[0]
        country_name = country_json['name']['common']
        search_city = country_json['capital'][0]
       
        population = f"{country_json['population']:,}"
    else:
        
        country_name = "Philippines"
        search_city = location_query
        population = "Information unavailable for city-level search"

    # API 2: OpenWeather
    api_key = "9e6155d6e7230f7192a96429d4616e0e"
    w_url = f"https://api.openweathermap.org/data/2.5/weather?q={search_city}&appid={api_key}&units=metric"
    w_res = requests.get(w_url)
    
    if w_res.status_code != 200:
        return None, f"Location '{search_city}' not found in weather database."
    
    w_json = w_res.json()

    
    return {
        "location": search_city,
        "country": country_name,
        "population_formatted": population,
        "temperature_celsius": round(w_json['main']['temp'], 1),
        "weather_condition": w_json['weather'][0]['description'].title(),
        "humidity": f"{w_json['main']['humidity']}%",
        "api_version": "v1.0"
    }, None