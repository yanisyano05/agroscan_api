from django.db import models
from django.contrib.auth import get_user_model
from garden_app.models import UserPlant
from disease_app.models import Disease

User = get_user_model()

class Prediction(models.Model):
    STATUS_CHOICES = [
        ('healthy', 'Sain'),
        ('infected', 'Malade'),
        ('unknown', 'Inconnu')
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    user_plant = models.ForeignKey(UserPlant, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='predictions/')
    predicted_disease = models.ForeignKey(Disease, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='unknown')
    confidence = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.user_plant.plant.name} - {self.status}"
    
class Identify(models.Model):
    user = models.ForeignKey('auth_app.User', on_delete=models.CASCADE)
    plant_name = models.CharField(max_length=255)
    is_healthy = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.plant_name} - {'Saine' if self.is_healthy else 'Malade'}"

