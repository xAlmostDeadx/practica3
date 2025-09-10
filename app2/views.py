from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

def app2(request):
    return HttpResponse("<h1>Hola Mundo desde app2</h1>"
                        "<p>JOSE LUISaaaaa</p>"
                        "<a>venegasaaaaaa</a>")
