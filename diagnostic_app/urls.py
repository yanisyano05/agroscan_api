from django.urls import path
from .views import DiagnosticListCreateView, DiagnosticDetailView

urlpatterns = [
    path('diagnostics/', DiagnosticListCreateView.as_view(), name='diagnostic-list-create'),
    path('diagnostics/<int:pk>/', DiagnosticDetailView.as_view(), name='diagnostic-detail'),
]
