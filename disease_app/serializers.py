from rest_framework import serializers
import json
from .models import Disease

class DiseaseSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True, allow_null=True)
    imageGalleryUrls = serializers.SerializerMethodField()
    symptoms = serializers.SerializerMethodField()
    treatment = serializers.SerializerMethodField()

    class Meta:
        model = Disease
        fields = [
            'id', 'name', 'common_name', 'description',
            'symptoms', 'treatment', 'image',
            'imageGalleryUrls'
        ]

    def get_imageGalleryUrls(self, obj):
        request = self.context.get('request')
        urls = []

        # Inclure l'image principale
        if obj.image:
            urls.append(
                request.build_absolute_uri(obj.image.url) if request else obj.image.url
            )

        # Ajouter les images supplémentaires si disponibles
        if hasattr(obj, 'images'):
            urls += [
                request.build_absolute_uri(img.image.url) if request else img.image.url
                for img in obj.images.all()
            ]

        return urls

    def get_symptoms(self, obj):
        try:
            return json.loads(obj.symptoms) if obj.symptoms else []
        except json.JSONDecodeError:
            return []

    def get_treatment(self, obj):
        try:
            return json.loads(obj.treatment) if obj.treatment else []
        except json.JSONDecodeError:
            return []
