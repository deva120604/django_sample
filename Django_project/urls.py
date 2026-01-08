from django.contrib import admin
from django.urls import path
from my_application import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home),
    path('Index/',views.index),
    path('user/',views.user)

]
