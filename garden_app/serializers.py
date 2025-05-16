from rest_framework import serializers
from .models import Garden, UserPlant

class GardenSerializer(serializers.ModelSerializer):
    class Meta:
        model = Garden
        fields = ['id', 'user', 'name', 'location']
        read_only_fields = ['user']

class UserPlantSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPlant
        fields = ['id', 'user', 'garden', 'plant', 'nickname', 'date_added']
        read_only_fields = ['user', 'date_added']
