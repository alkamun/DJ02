from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    cfg = { "page": "home"}
    return render(request, 'main/index.html', cfg)

def news(request):
    cfg = { "page": "news"}
    return render(request, 'main/news.html', cfg)

def data(request):
    cfg = { "page": "data"}
    return render(request, 'main/data.html', cfg)

def about(request):
    cfg = { "page": "about"}
    return render(request, 'main/about.html', cfg)