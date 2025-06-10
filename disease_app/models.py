from django.db import models

from plantes.models import Plante


class Disease(models.Model): 
    name = models.CharField(max_length=255, unique=True)
    common_name = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    symptoms = models.TextField(blank=True, null=True)  # JSON string
    treatment = models.TextField(blank=True, null=True)  # JSON string
    plants = models.ManyToManyField(Plante, related_name='diseases', blank=True)
    image = models.ImageField(upload_to='diseases/', blank=True, null=True)

    def __str__(self):
        return self.name


class DiseaseImage(models.Model):
    disease = models.ForeignKey(Disease, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='disease_images/')

    def __str__(self):
        return f"Image pour {self.disease.name}"
