from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('survey/sukces/', views.success_page, name='success'),
]
