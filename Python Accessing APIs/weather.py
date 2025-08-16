import requests

def get_weather(city, units='metric', api_key='6fa7815edee9cd4556e13361a1227937'):
    # http://api.openweathermap.org/data/2.5/forecast?q=kingston&appid=6fa7815edee9cd4556e13361a1227937&units=metric
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units={units}"
    r = requests.get(url)
    content = r.json()
    with open('data.txt', 'a') as file:
        # iterate through a dictionary list
        for item in content['list']:
            file.write(f"{item['dt_txt']}, {item['main']['temp']}, {item['weather'][0]['description']}\n")
        # return content


print(get_weather(city='Kingston'))