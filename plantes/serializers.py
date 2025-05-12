from rest_framework import serializers
from .models import Plante, Categorie

class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = '__all__'

class PlanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plante
        fields = '__all__'
        read_only_fields = ['utilisateur']
