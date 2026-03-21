import requests

def get_unified_data(location):
    
    SIMULATE_500_FAILURE = False 
    
    WEATHER_API_KEY = '9e6155d6e7230f7192a96429d4616e0e'
    domain = "api.openweathermap.org"
    
    if SIMULATE_500_FAILURE: 
        domain = "api.openweatherFAKE.org" 
    
    weather_url = f"https://{domain}/data/2.5/weather?q={location}&appid={WEATHER_API_KEY}&units=metric"

    try:
       
        w_res = requests.get(weather_url, timeout=5)
        
      
        if w_res.status_code == 404:
            return None, f"Location '{location}' not found in weather database."
        elif w_res.status_code != 200:
            return None, "External Weather API returned an error."

        w_data = w_res.json()
        country_code = w_data.get('sys', {}).get('country')

        country_url = f"https://restcountries.com/v3.1/alpha/{country_code}"
        c_res = requests.get(country_url, timeout=5)
        
        population = "N/A"
        actual_country = "Unknown"

        if c_res.status_code == 200:
            c_data = c_res.json()[0]
            actual_country = c_data.get('name', {}).get('common')
            pop_raw = c_data.get('population', 0)
            
            population = f"{pop_raw:,}"

        unified_response = {
            "location_queried": location.title(),
            "country": actual_country,
            "population": population,
            "weather": {
                "temperature_celsius": round(w_data['main']['temp'], 1),
                "condition": w_data['weather'][0]['description'].capitalize(),
                "humidity": f"{w_data['main']['humidity']}%"
            },
            "api_version": "v1.0"
        }

        return unified_response, None

    except Exception as e:
  
        return None, f"CRITICAL ERROR: Connection to external service failed. ({str(e)})"