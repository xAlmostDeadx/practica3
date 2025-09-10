from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

def app1(request):
    return HttpResponse("<h1>Hola Mundo desde app1</h1>"
                        "<p>JOSE LUIS</p>"
                        "<a>venegas</a>")



    
    