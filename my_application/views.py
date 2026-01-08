from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render
# Create your views here.

def home(request):
    msg="<h1>welcome to django framework</h1>"
    return HttpResponse(msg)

def index(request):
    return HttpResponse("<h1>this is index page</h1>")

def user(request):
    return HttpResponse("<h1>this is user page</h1>")
def home(request):
    context = {
        'name': 'Devasri'
    }
    return render(request, 'my_application/home.html', context)

def index(request):
    return render(request, 'my_application/index.html')

def user(request):
    return render(request, 'my_application/user.html')