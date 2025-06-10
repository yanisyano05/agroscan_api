from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.nom

class Plante(models.Model):
    nom = models.CharField(max_length=100)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, null=True, blank=True,related_name='plantes')
    image = models.ImageField(upload_to='plantes/', null=True, blank=True)

    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE, related_name='plantes')
    chimical_name = models.TextField(blank=True, null= True)
    description = models.TextField(blank=True, null = True)

    def __str__(self):
        return self.nom

