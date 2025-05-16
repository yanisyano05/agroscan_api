from rest_framework import generics, permissions
from rest_framework.parsers import MultiPartParser, FormParser
from .models import PlantImage
from .serializers import PlantImageSerializer

class PlantImageListCreateView(generics.ListCreateAPIView):
    serializer_class = PlantImageSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        return PlantImage.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
