from django.urls import path, include
from  helloWorld import views


urlpatterns = [
    path('', views.hello, name="hello"),   
]