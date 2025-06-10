from django.urls import path
from .views import PredictDiseaseView, PredictionCreateView

urlpatterns = [
    path('predict/', PredictDiseaseView.as_view(), name='predict-disease'),
]
