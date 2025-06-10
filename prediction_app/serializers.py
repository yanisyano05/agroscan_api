from rest_framework import serializers

from garden_app.models import UserPlant
from .models import Prediction

class PredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prediction
        fields = '__all__'
        read_only_fields = ['user', 'status', 'confidence', 'predicted_disease', 'created_at']

    