# Dans votre fichier serializers.py (où se trouve UserPlantSerializer)

from rest_framework import serializers
from .models import Garden, UserPlant # Importez vos modèles
# Assurez-vous d'importer le modèle Categorie car nous allons le référencer
from plantes.models import Plante, Categorie # Assurez-vous que Categorie est bien importé ici

class GardenSerializer(serializers.ModelSerializer):
    class Meta:
        model = Garden
        fields = ['id', 'user', 'name', 'location']
        read_only_fields = ['user']

class UserPlantSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()  # Champ virtuel


    categorie = serializers.StringRelatedField()

    class Meta:
        model = UserPlant
        fields = '__all__'
        read_only_fields = ['user', 'date_added']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image and hasattr(obj.image, 'url'):
            return request.build_absolute_uri(obj.image.url)
        return None

