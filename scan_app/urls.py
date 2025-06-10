from django.urls import path
from .views import SyncScanAPIView

urlpatterns = [
    path('api/sync-scan/', SyncScanAPIView.as_view(), name='sync-scan'),
]
