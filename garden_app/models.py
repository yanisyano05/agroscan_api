from django.db import models
from django.contrib.auth import get_user_model
from plantes.models import Plante

User = get_user_model()

class Garden(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.user.username}"

class UserPlant(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    garden = models.ForeignKey(Garden, on_delete=models.CASCADE, related_name="user_plants")
    plant = models.ForeignKey(Plante, on_delete=models.CASCADE)
    nickname = models.CharField(max_length=100, blank=True, null=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.plant.name}"
