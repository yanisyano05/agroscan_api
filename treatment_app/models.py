from django.db import models
from disease_app.models import Disease

class Treatment(models.Model):
    disease = models.ForeignKey(Disease, on_delete=models.CASCADE, related_name='treatments')
    title = models.CharField(max_length=100)
    description = models.TextField()
    product_name = models.CharField(max_length=100, blank=True, null=True)
    application_instructions = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.title} for {self.disease.name}"
