from django.db import models

# Create your models here.
class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('reception', 'Recepcionista'),
        ('guest', 'Huésped'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='guest')