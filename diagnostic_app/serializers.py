from rest_framework import serializers

from garden_app.models import UserPlant
from .models import Diagnostic

class UserPlantNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPlant
        fields = ['nickname']

class DiagnosticSerializer(serializers.ModelSerializer):
    plant_name = serializers.SerializerMethodField()
    class Meta:
        model = Diagnostic
        fields = '__all__'
        read_only_fields = ['user', 'created_at']
        
    def get_plant_name(self, obj):
        # Assurez-vous que user_plant et user_plant.plant existent
        if obj.user_plant:
            if obj.user_plant.nickname:
                return obj.user_plant.nickname
            elif obj.user_plant.plant and obj.user_plant.plant.nom:
                return obj.user_plant.plant.nom
        return None # Ou une chaîne vide si aucun nom n'est trouvé
