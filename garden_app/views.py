from requests import Response
from rest_framework import generics, permissions
from .models import Garden, UserPlant
from .serializers import GardenSerializer, UserPlantSerializer
from plantes.models import Plante

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes

class GardenListCreateView(generics.ListCreateAPIView):
    queryset = Garden.objects.all()
    serializer_class = GardenSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Garden.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class GardenDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = GardenSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Garden.objects.filter(user=self.request.user)

class UserPlantListCreateView(generics.ListCreateAPIView):
    serializer_class = UserPlantSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return UserPlant.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_serializer_context(self):
        # On ajoute le request dans le contexte pour le serializer
        context = super().get_serializer_context()
        context['request'] = self.request
        return context


class UserPlantDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = UserPlantSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return UserPlant.objects.filter(user=self.request.user)

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context
    
class ToggleFavoriteUserPlant(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk, format=None):
        try:
            # Récupérer la plante de l'utilisateur par son ID (pk)
            # et s'assurer qu'elle appartient à l'utilisateur authentifié
            user_plant = UserPlant.objects.get(pk=pk, user=request.user)
        except UserPlant.DoesNotExist:
            return Response(
                {'error': 'Plante non trouvée ou non autorisée.'},
                status=status.HTTP_404_NOT_FOUND
            )

        # Récupérer la nouvelle valeur de 'is_favorite' du corps de la requête
        # La valeur doit être un booléen (True ou False)
        is_favorite = request.data.get('is_favorite', None)

        if is_favorite is None:
            return Response(
                {'error': 'Le champ "is_favorite" est requis et doit être un booléen.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Mettre à jour le champ is_favorite et sauvegarder
        user_plant.is_favorite = bool(is_favorite) # S'assurer que c'est un booléen
        user_plant.save()

        # Retourner la plante mise à jour sérialisée
        serializer = UserPlantSerializer(user_plant, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    