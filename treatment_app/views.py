from rest_framework import generics, permissions
from .models import Treatment
from .serializers import TreatmentSerializer

class TreatmentListView(generics.ListAPIView):
    queryset = Treatment.objects.all()
    serializer_class = TreatmentSerializer
    permission_classes = [permissions.AllowAny]

class TreatmentByDiseaseView(generics.ListAPIView):
    serializer_class = TreatmentSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        disease_id = self.kwargs['disease_id']
        return Treatment.objects.filter(disease__id=disease_id)
