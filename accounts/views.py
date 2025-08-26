from django.http import HttpResponse

def ping(request):
    return HttpResponse("accounts app is alive")

from django.shortcuts import render

# Create your views here.
