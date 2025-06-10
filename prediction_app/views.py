
import re 
from django.db import IntegrityError
from rest_framework import generics, permissions
from rest_framework.parsers import MultiPartParser, FormParser
from diagnostic_app.models import Diagnostic
from plantes.models import Plante
from garden_app.models import Garden, UserPlant
from plantimage_app.models import PlantImage
from .models import Identify, Prediction
from .serializers import PredictionSerializer
import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from disease_app.models import Disease
import requests
import traceback
import traceback
import logging
import requests
from django.core.files.base import ContentFile
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.core.files.base import ContentFile
import requests
import logging




from django.core.files.base import ContentFile
# Assurez-vous que tous vos imports de modèles sont bien en place en haut du fichier

class PredictionCreateView(generics.ListCreateAPIView):
    queryset = Prediction.objects.all()
    serializer_class = PredictionSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        return Prediction.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        # 🧠 ICI: On pourrait déclencher l'appel IA vers le backend IA ici (ou via signal/celery)


logger = logging.getLogger(__name__)

# Mapping IA brut (à copier depuis ton modèle)
labels_ia = {
    "0": "Apple___Apple_scab",
    "1": "Apple___Black_rot",
    "2": "Apple___Cedar_apple_rust",
    "3": "Apple___healthy",
    "4": "Blueberry___healthy",
    "5": "Cherry_(including_sour)___Powdery_mildew",
    "6": "Cherry_(including_sour)___healthy",
    "7": "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot",
    "8": "Corn_(maize)___Common_rust_",
    "9": "Corn_(maize)___Northern_Leaf_Blight",
    "10": "Corn_(maize)___healthy",
    "11": "Grape___Black_rot",
    "12": "Grape___Esca_(Black_Measles)",
    "13": "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
    "14": "Grape___healthy",
    "15": "Orange___Haunglongbing_(Citrus_greening)",
    "16": "Peach___Bacterial_spot",
    "17": "Peach___healthy",
    "18": "Pepper_bell___Bacterial_spot",
    "19": "Pepper_bell___healthy",
    "20": "Potato___Early_blight",
    "21": "Potato___Late_blight",
    "22": "Potato___healthy",
    "23": "Raspberry___healthy",
    "24": "Soybean___healthy",
    "25": "Squash___Powdery_mildew",
    "26": "Strawberry___Leaf_scorch",
    "27": "Strawberry___healthy",
    "28": "Tomato___Bacterial_spot",
    "29": "Tomato___Early_blight",
    "30": "Tomato___Late_blight",
    "31": "Tomato___Leaf_Mold",
    "32": "Tomato___Septoria_leaf_spot",
    "33": "Tomato___Spider_mites Two-spotted_spider_mite",
    "34": "Tomato___Target_Spot",
    "35": "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "36": "Tomato___Tomato_mosaic_virus",
    "37": "Tomato___healthy"
}

# Labels en BDD (repris de ton modèle)
labels_bdd = [
    'Apple_scab', 'Apple_black_rot', 'Apple_cedar_apple_rust', 'Apple_healthy',
    'Blueberry_healthy', 'Cherry_powdery_mildew', 'Cherry_healthy',
    'Corn_gray_leaf_spot', 'Corn_common_rust', 'Corn_northern_leaf_blight',
    'Corn_healthy', 'Grape_black_rot', 'Grape_black_measles',
    'Grape_leaf_blight_(Isariopsis_leaf_spot)', 'Grape_healthy',
    'Orange_Haunglongbing_(Citrus_greening)', 'Peach_bacterial_spot',
    'Peach_healthy', 'Pepper,_bell_bacterial_spot', 'Pepper,_bell_healthy',
    'Potato_early_blight', 'Potato_late_blight', 'Potato_healthy',
    'Raspberry_healthy', 'Soy_healthy', 'Squash_powdery_mildew',
    'Strawberry_leaf_scorch', 'Strawberry_healthy', 'Tomato_bacterial_spot',
    'Tomato_early_blight', 'Tomato_late_blight', 'Tomato_leaf_mold',
    'Tomato_septoria_leaf_spot', 'Tomato_spider_mites_two-spotted_spider_mite',
    'Tomato_target_spot', 'Tomato_mosaic_virus', 'Tomato_yellow_leaf_curl_virus',
    'Tomato_healthy',
]

# Fonction de normalisation
def normalize_label(label):
    label = re.sub(r"\(.*?\)", "", label)
    label = label.replace("___", "_")
    label = label.replace(" ", "_")
    label = label.replace(",", "")  # pour les noms avec Pepper,_bell
    return label.lower().strip("_")

# Création du mapping IA index → BDD name
normalized_bdd = [normalize_label(label) for label in labels_bdd]
ia_to_bdd_mapping = {}

for idx, raw_label in labels_ia.items():
    norm = normalize_label(raw_label)
    if norm in normalized_bdd:
        ia_to_bdd_mapping[idx] = labels_bdd[normalized_bdd.index(norm)]

class PredictDiseaseView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, format=None):
        image = request.FILES.get('image')
        action = request.data.get('action')

        if not image or action != 'diagnose':
            return Response({'error': 'Image et action "diagnose" sont requis.'}, status=400)

        try:
            # 1. Lecture image
            image_content = image.read()
            image.seek(0)

            # 2. Appel API IA
            files = {'file': (image.name, image_content, image.content_type)}
            try:
                response = requests.post('http://localhost:8001/predict', files=files, timeout=10)
            except requests.RequestException:
                return Response({'error': 'Erreur de connexion à l’IA.'}, status=500)

            if response.status_code != 200:
                return Response({'error': 'Échec de prédiction IA.'}, status=500)

            result = response.json()
            predicted_label = result.get('predicted_label')
            confidence = result.get('confidence', 0)

            if not predicted_label:
                return Response({'error': 'Label de prédiction manquant.'}, status=400)

            is_healthy = 'healthy' in predicted_label.lower()
            status_pred = 'healthy' if is_healthy else 'infected'

            # 3. Stockage brut du label
            Identify.objects.create(
                user=request.user,
                plant_name=predicted_label,
                is_healthy=is_healthy
            )

            # 4. Recherche de la maladie
            try:
                disease = Disease.objects.get(name=predicted_label)
            except Disease.DoesNotExist:
                return Response({'error': f"Maladie '{predicted_label}' introuvable en base."}, status=404)

            # 5. Création de UserPlant
            plant = disease.plants.filter(utilisateur=request.user).first()
            user_plant = UserPlant.objects.create(
                user=request.user,
                image=image,
                plant=plant,
                nickname=plant.nom if plant else predicted_label,
                categorie=plant.categorie if plant else None,
                status=status_pred
            )

            # 6. Stocker l'image
            plant_image = PlantImage(user_plant=user_plant, user=request.user)
            plant_image.image.save(image.name, ContentFile(image_content))
            plant_image.save()

            # 7. Prédiction
            prediction = Prediction.objects.create(
                user=request.user,
                user_plant=user_plant,
                image=plant_image.image,
                predicted_disease=disease,
                confidence=confidence,
                status=status_pred
            )

            # 8. Diagnostic
            Diagnostic.objects.create(
                user=request.user,
                user_plant=user_plant,
                disease_name=disease.common_name,
                symptom_description=disease.symptoms if not is_healthy else "Aucun symptôme détecté.",
                severity=status_pred,
                recommendation=disease.treatment if not is_healthy else "Bonnes pratiques générales recommandées.",
                image=plant_image.image,
                created_at=prediction.created_at,
                prediction_confidence=confidence,
                source='ia',
            )

            # 9. Réponse
            data = {
                'prediction_id': prediction.id,
                'status': status_pred,
                'confidence': confidence,
                'image_url': request.build_absolute_uri(plant_image.image.url),
                'plant_name': predicted_label,
                'user_plant_id': user_plant.id,
                'disease_id': disease.id,
                'disease_name': disease.name,
                'common_disease_name': disease.common_name,
            }

            if not is_healthy:
                data.update({
                    'description': disease.description,
                    'symptoms': disease.symptoms,
                    'category_name': plant.categorie.nom if plant and plant.categorie else None,
                    'treatment': disease.treatment,
                })
            else:
                data['message'] = "Plante saine détectée."

            return Response(data, status=201)

        except Exception as e:
            logger.exception("Erreur dans PredictDiseaseView:")
            return Response({'error': str(e)}, status=500)

        
