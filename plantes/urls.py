from django.urls import path
from .views import (
    CategorieListCreateView,
    PlanteListCreateView,
    PlanteDetailView,
)

urlpatterns = [
    path('categories/', CategorieListCreateView.as_view(), name='categories'),
    path('plantes/', PlanteListCreateView.as_view(), name='plantes-list'),
    path('plantes/<int:pk>/', PlanteDetailView.as_view(), name='plante-detail'),
]
