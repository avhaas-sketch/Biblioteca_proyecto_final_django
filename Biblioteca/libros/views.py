from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def Biblioteca (request): 
    return HttpResponse ("Esta será tu biblioteca"),

