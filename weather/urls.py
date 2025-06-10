from django.urls import path
from .views import MeteoView

urlpatterns = [
    path('meteo/', MeteoView.as_view(), name='meteo'),
]
