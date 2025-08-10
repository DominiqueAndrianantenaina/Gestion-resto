from django.db import models

class Reservation(models.Model):
    CAT = [
        ('deux', '2 personnes'),
        ('trois', '3 personnes'),
        ('quatre', '4 personnes'),
        ('cinq plus', '5-10 personnes')
        ]

    H_CAT = [
        ('18:30', '18:30'),
        ('18:45', '18:45'),
        ('19:00', '19:00'),
        ('19:15', '19:15')
        ]

    name = models.CharField(max_length=100)
    nombre = models.CharField(
        max_length=40,
        choices=CAT,
        default='Nombre'
        )
    date = models.DateField()
    heure = models.CharField(
        max_length=5,
        choices=H_CAT,
        default='Heure'
        )
    def __str__(self):
        return self.name