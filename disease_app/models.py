from django.db import models
from plantes.models import Plante

class Disease(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    symptoms = models.TextField()
    treatment = models.TextField()
    plants = models.ManyToManyField(Plante, related_name='diseases')

    def __str__(self):
        return self.name
