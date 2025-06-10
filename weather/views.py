from django.shortcuts import render
import random
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone

class MeteoView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Génération de fausses données météo aléatoires
        data = {
            "temperature": round(random.uniform(25, 35), 1),  
            "humidity": random.randint(50, 80),             
            "weather": random.choice(["Ensoleillé", "Nuageux", "Pluvieux"]),
            "wind_speed": round(random.uniform(5, 20), 1),  
            "last_updated": timezone.now().isoformat()       # date ISO 8601
        }
        return Response(data)
