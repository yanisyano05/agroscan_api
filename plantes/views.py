from rest_framework import generics, permissions
from .models import Plante, Categorie
from .serializers import PlanteSerializer, CategorieSerializer

# Catégories : List / Create
class CategorieListCreateView(generics.ListCreateAPIView):
    queryset = Categorie.objects.all()
    serializer_class = CategorieSerializer
    permission_classes = [permissions.IsAuthenticated]

# Plantes : ListCreate (par utilisateur)
class PlanteListCreateView(generics.ListCreateAPIView):
    serializer_class = PlanteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.plantes.all()

    def perform_create(self, serializer):
        serializer.save(utilisateur=self.request.user)

# Plante : RetrieveUpdateDelete
class PlanteDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PlanteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.plantes.all()
