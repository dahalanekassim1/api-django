from django.db import models

class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=150, default="Inconnu")
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titre
