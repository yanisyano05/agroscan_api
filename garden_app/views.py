from rest_framework import generics, permissions
from .models import Garden, UserPlant
from .serializers import GardenSerializer, UserPlantSerializer
from plantes.models import Plante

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

class UserPlantDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = UserPlantSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return UserPlant.objects.filter(user=self.request.user)
