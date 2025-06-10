from rest_framework import serializers
from .models import Plante, Categorie

class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = '__all__'

class PlanteSerializer(serializers.ModelSerializer):
    categorie = serializers.CharField(source='categorie.nom', read_only=True)
    common_disease_names = serializers.SerializerMethodField()

    class Meta:
        model = Plante
        fields = '__all__'
        read_only_fields = ['utilisateur']

    def get_common_disease_names(self, obj):
        noms_communs = obj.diseases.values_list('common_name', flat=True)
        return [
            name for name in noms_communs 
            if name and 'sain' not in name.lower()
        ]

