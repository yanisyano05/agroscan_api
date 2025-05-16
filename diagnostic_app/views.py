from rest_framework import generics, permissions
from .models import Diagnostic
from .serializers import DiagnosticSerializer

class DiagnosticListCreateView(generics.ListCreateAPIView):
    serializer_class = DiagnosticSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Diagnostic.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class DiagnosticDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = DiagnosticSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Diagnostic.objects.filter(user=self.request.user)
