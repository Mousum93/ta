from django.urls import path 
from myapp.views import * 

urlpatterns = [
    path('post',Post,name="post"),
    path('get',Get,name="get")
]