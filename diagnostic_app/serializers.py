from rest_framework import serializers
from .models import Diagnostic

class DiagnosticSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diagnostic
        fields = [
            'id', 'user', 'user_plant', 'disease_name',
            'symptom_description', 'severity', 'recommendation',
            'image', 'created_at'
        ]
        read_only_fields = ['user', 'created_at']
