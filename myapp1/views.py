from django.shortcuts import render

# Create your views here.
import urllib.request
import json
from django.contrib import messages

def index(request):
    data = {}
    try:
        if request.method == 'POST':
            city = request.POST['city']
        
            source = urllib.request.urlopen('http://api.openweathermap.org/data/2.5/weather?q='+ city +'&units=metric&appid=c01735e42741749c76473b2ddbe1ff0b').read()
            all_data = json.loads(source)

            data = {
                "city_name": city,
                "country_code" : str(all_data['sys']['country']),
                "coordinate": str(all_data['coord']['lon'])+', '+str(all_data['coord']['lat']),
                "temp": str(all_data['main']['temp'])+' °C',
                "pressure": str(all_data['main']['pressure']),
                "humidity": str(all_data['main']['humidity']),
                "main": str(all_data['weather'][0]['main']),
                "description":str(all_data['weather'][0]['description']),
                "icon":all_data['weather'][0]['icon'],
            }
            print(data)
        return render(request,"main/index.html", data)
    except Exception:
        return render(request,"main/index.html", {"mymessage" : "Invalid Input!!"})
    

