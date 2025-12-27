import requests

class Weather:
    def __init__(self,city,temp,desc):
        self.city = city
        self.temp = temp
        self.desc = desc

    def __str__(self):
        return f'[{self.city}] Temp: {self.temp:.1f}°C | Condition: {self.desc}'


def create_weather_object(data):
    name = data['name']
    temp_c = data['main']['temp'] - 273.15
    description = data['weather'][0]['description']
    return Weather(name,temp_c,description)

def get_weather_data(city_name, api_key):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return create_weather_object(data)
        elif response.status_code == 401:
            print('Error: Invalid API Key. Please wait for activation.')
            return None
        elif response.status_code == 404:
            print(f"Error: City '{city_name}' not found.")
            return None
        else:
            print(f'Error: Unexpected status code {response.status_code}')
            return None
    except Exception as ex:
        print(f'An error occured: {ex}')
        return None

def main():
    my_api_key = "f998b829cd88de368a4846f1f8f0f030"
    print('--- Welcome to Weather Assistant ---')

    while True:
        print('\n' + '-'*30)
        city = input('Enter city name (q for quit): ').strip()

        if city.lower() == 'q':
            print('Goodbye')
            break
            
        if not city:
            print('Please enter a valid city name.')
            continue

        weather_info = get_weather_data(city,my_api_key)

        if weather_info:
            print('\nResult:') 
            print(weather_info)

if __name__ == '__main__':
    main()

