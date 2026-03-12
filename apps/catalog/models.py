from django.db import models
import uuid
from django.db import models


class Equipement(models.Model):

    STATUT_CHOICES = [
        ('DISPONIBLE', 'Disponible'),
        ('RESERVE', 'Réservé'),
        ('EN_LOCATION', 'En location'),
        ('MAINTENANCE', 'Maintenance'),
    ]
    # ── champs du diagramme ──────────────────
    nom = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    marque = models.CharField(max_length=100)
    modele  = models.CharField(max_length=100)
    qrCode = models.CharField(max_length=255, unique=True, blank=True)
    prix= models.FloatField()
    statut  = models.CharField(max_length=50, choices=STATUT_CHOICES, default='DISPONIBLE')
    valeurRemplacement= models.FloatField(default=0)
    dateAchat= models.DateTimeField(null=True, blank=True)
    derniereMaintenance = models.DateTimeField(null=True, blank=True)
    compteurUtilisation = models.IntegerField(default=0) 
    categorie     = models.CharField(max_length=100, blank=True)
    ficheTechnique = models.TextField(blank=True)

    class Meta:
        db_table = "equipement"

    def save(self, *args, **kwargs):
        if not self.qrCode:
            self.qrCode = str(uuid.uuid4())
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nom} ({self.modele})"

class EquipementPhoto(models.Model):
    equipement = models.ForeignKey(
        Equipement,
        on_delete=models.CASCADE,
        related_name='photos'
    )
    image = models.ImageField(upload_to='equipements/')
    date_upload = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Photo {self.id} - {self.equipement.nom}"