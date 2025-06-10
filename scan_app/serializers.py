from rest_framework import serializers
from .models import SyncedScanResult

class SyncedScanResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = SyncedScanResult
        fields = '__all__'
