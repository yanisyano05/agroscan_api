from django.db import models
from django.contrib.auth import get_user_model
from plantes.models import Categorie, Plante

User = get_user_model()

class Garden(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.user.username}"

class UserPlant(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    garden = models.ForeignKey(
        Garden,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="user_plants"
    )
    plant = models.ForeignKey(
        Plante,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    nickname = models.CharField(max_length=100, blank=True, null=True)
    date_added = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='user_plants/', null=True, blank=True)
    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="user_plants_by_category"
    )
    STATUS_CHOICES = [
        ('sain', 'Sain'),
        ('malade', 'Malade'),
        ('inconnu', 'Inconnu'),
    ]
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='inconnu',
        null=True,
        blank=True
    )
    # NOUVEAU CHAMP : Pour gérer les favoris
    is_favorite = models.BooleanField(default=False) # False par défaut

    class Meta:
        verbose_name = "Plante de l'utilisateur"
        verbose_name_plural = "Plantes des utilisateurs"
        ordering = ['-date_added']

    def save(self, *args, **kwargs):
        if not self.garden and self.user:
            try:
                default_garden = Garden.objects.get(id=2) 
                self.garden = default_garden
            except Garden.DoesNotExist:
                pass

        if not self.nickname and self.plant:
            self.nickname = self.plant.nom
        elif not self.nickname:
            self.nickname = "Ma plante"

        if self.plant and self.plant.categorie:
            self.categorie = self.plant.categorie
        elif not self.categorie:
            self.categorie = None

        super().save(*args, **kwargs)

    def __str__(self):
        plant_name = self.plant.nom if self.plant else "N/A"
        return f"{self.user.username} - {self.nickname or plant_name}"
    
