from django.urls import path
from .views import (
    GardenListCreateView,
    GardenDetailView,
    ToggleFavoriteUserPlant,
    UserPlantListCreateView,
    UserPlantDetailView
)

urlpatterns = [
    path('gardens/', GardenListCreateView.as_view(), name='garden-list-create'),
    path('gardens/<int:pk>/', GardenDetailView.as_view(), name='garden-detail'),
    path('userplants/', UserPlantListCreateView.as_view(), name='userplant-list-create'),
    path('userplants/<int:pk>/', UserPlantDetailView.as_view(), name='userplant-detail'),
    path('userplants/<int:pk>/toggle-favorite/', ToggleFavoriteUserPlant.as_view(), name='toggle-favorite-user-plant'),
]
