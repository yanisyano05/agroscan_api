from django.urls import path
from .views import PlantListView, UserPlantListCreateView, UserPlantDetailView

urlpatterns = [
    path('plants/', PlantListView.as_view(), name='plant-list'),
    path('myplants/', UserPlantListCreateView.as_view(), name='userplant-list-create'),
    path('myplants/<int:pk>/', UserPlantDetailView.as_view(), name='userplant-detail'),
]