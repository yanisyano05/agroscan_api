from rest_framework import generics, permissions
from .models import Diagnostic
from .serializers import DiagnosticSerializer

class DiagnosticListCreateView(generics.ListCreateAPIView):
    queryset = Diagnostic.objects.all()
    serializer_class = DiagnosticSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save()
