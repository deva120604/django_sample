from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home(request):
    msg="<h1>welcome to django framework</h1>"
    return HttpResponse(msg)

def index(request):
    return HttpResponse("<h1>this is index page</h1>")

def users(request):
    return HttpResponse("<h1>this is usesr page</h1>")