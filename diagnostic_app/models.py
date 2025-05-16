from django.db import models
from django.contrib.auth import get_user_model
from garden_app.models import UserPlant

User = get_user_model()

class Diagnostic(models.Model):
    SEVERITY_CHOICES = [
        ('faible', 'Faible'),
        ('modéré', 'Modéré'),
        ('élevé', 'Élevé')
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    user_plant = models.ForeignKey(UserPlant, on_delete=models.CASCADE, related_name='diagnostics')
    disease_name = models.CharField(max_length=255)
    symptom_description = models.TextField()
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES)
    recommendation = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='diagnostic_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    prediction_confidence = models.FloatField(blank=True, null=True)
    source = models.CharField(max_length=20, choices=[('manuel', 'Manuel'), ('ia', 'IA')], default='ia')

    def __str__(self):
        return f"{self.user.username} - {self.disease_name} ({self.severity})"
