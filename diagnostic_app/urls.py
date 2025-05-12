from django.urls import path
from .views import DiagnosticListCreateView

urlpatterns = [
    path('', DiagnosticListCreateView.as_view(), name='diagnostic-list-create'),
]
