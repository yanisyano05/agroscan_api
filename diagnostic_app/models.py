from django.db import models
from django.conf import settings
from plantes.models import Plante
from garden_app.models import Garden

class Diagnostic(models.Model):
    garden = models.ForeignKey(Garden, on_delete=models.CASCADE, related_name="diagnostics")
    plante = models.ForeignKey(Plante, on_delete=models.CASCADE, related_name="diagnostics")
    maladie = models.CharField(max_length=100)
    confiance = models.FloatField()
    image = models.ImageField(upload_to='diagnostic_images/', null=True, blank=True)
    commentaire = models.TextField(blank=True)
    date_diagnostic = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.plante.nom} - {self.maladie} ({self.confiance}%)"
