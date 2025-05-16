from django.urls import path
from .views import PlantImageListCreateView

urlpatterns = [
    path('', PlantImageListCreateView.as_view(), name='plantimage-list-create'),
]
