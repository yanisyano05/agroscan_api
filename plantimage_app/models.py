from django.db import models
from django.contrib.auth import get_user_model
from garden_app.models import UserPlant

User = get_user_model()

class PlantImage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    user_plant = models.ForeignKey(UserPlant, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='plant_images/')
    note = models.TextField(blank=True, null=True)
    taken_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.user_plant.plant.name} - {self.taken_at.strftime('%Y-%m-%d')}"
