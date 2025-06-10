from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import IsAuthenticated
from .services.plant_predictor import PlantPredictor
from prediction_app.models import Prediction
from disease_app.models import Disease
from garden_app.models import UserPlant
from django.core.files.storage import default_storage

class PredictDiseaseView(APIView):
    parser_classes = [MultiPartParser]
    permission_classes = [IsAuthenticated]

    def post(self, request, format=None):
        image = request.FILES.get('image')
        user_plant_id = request.data.get('user_plant')

        if not image or not user_plant_id:
            return Response({'error': 'Image et user_plant requis'}, status=400)

        # Enregistrement temporaire
        image_path = default_storage.save(f'temp/{image.name}', image)

        predictor = PlantPredictor()
        predicted_label, confidence = predictor.predict(default_storage.path(image_path))

        # Recherche de la maladie liée
        disease = Disease.objects.filter(name__iexact=predicted_label.replace('_', ' ')).first()

        # Création d'une prédiction
        user_plant = UserPlant.objects.get(id=user_plant_id)
        prediction = Prediction.objects.create(
            user=request.user,
            user_plant=user_plant,
            image=image,
            predicted_disease=disease,
            confidence=confidence,
            status='infected' if disease else 'unknown'
        )

        return Response({
            'disease': predicted_label,
            'confidence': confidence,
            'prediction_id': prediction.id,
            'status': prediction.status
        })
