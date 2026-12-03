from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("terms/", views.term_list, name="term_list"),
    path("terms/add/", views.term_add, name="term_add"),
    path("stats/", views.stats, name="stats"),
]
