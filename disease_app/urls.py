from django.urls import path
from .views import DiseaseListCreateView, DiseaseDetailView

urlpatterns = [
    path('', DiseaseListCreateView.as_view(), name='disease-list-create'),
    path('<int:pk>/', DiseaseDetailView.as_view(), name='disease-detail'),
]
