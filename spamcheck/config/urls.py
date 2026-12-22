from django.urls import path
from classifier import views

urlpatterns = [
    path("", views.home, name="home"),
    path("performance/", views.performance, name="performance"),
    path("api/classify/", views.api, name="api"),
]
