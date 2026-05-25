from django.shortcuts import render
from django.http import HttpResponse

def home(requests):
    return render(requests, "todosapp/home.html")

def index(requests):
    return render(requests, "todosapp/index.html")