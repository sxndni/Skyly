from django.shortcuts import render

# Create your views here.

import requests
api_key='2d617ed709c78d34dd1ead27f9e8e9bc'

def home(request):
    data=None

    if 'cityname' in request.GET:
        city_name=request.GET['cityname']
        resp=requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}')
        data=resp.json()

    return render(request,'home.html',{'data':data})