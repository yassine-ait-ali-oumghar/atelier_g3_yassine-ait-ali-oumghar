from django.contrib.auth.models import AbstractUser
from django.db import models

# Atelier 3 - Travail a faire : Modele CustomUser
class CustomUser(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Téléphone")
    address = models.TextField(blank=True, null=True, verbose_name="Adresse")
    city = models.CharField(max_length=100, blank=True, null=True, verbose_name="Ville")
    zip_code = models.CharField(max_length=10, blank=True, null=True, verbose_name="Code Postal")
    profile_image = models.ImageField(upload_to='users/', blank=True, null=True, verbose_name="Photo de profil")

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"
