from rest_framework import serializers
from .models import Plant, UserPlant

class PlantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plant
        fields = ['id', 'name', 'category']

class UserPlantSerializer(serializers.ModelSerializer):
    plant_detail = PlantSerializer(source='plant', read_only=True)

    class Meta:
        model = UserPlant
        fields = ['id', 'plant', 'plant_detail', 'nickname', 'date_added']
        read_only_fields = ['date_added']