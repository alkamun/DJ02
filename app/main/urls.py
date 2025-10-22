from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('news', views.news, name='news'),
    path('data', views.data, name='data'),
    path('about', views.about, name='about'),
]