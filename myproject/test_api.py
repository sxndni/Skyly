import requests

weather_api="https://api.openweathermap.org/data/2.5/weather?q={city name}&appid={API key}"

api_key='2d617ed709c78d34dd1ead27f9e8e9bc'
city_name='kolkata'
resp=requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}')

print(resp)

print(resp.json())

