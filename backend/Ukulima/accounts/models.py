from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.
class CustomUser(AbstractUser):

    class Role(models.TextChoices):
        ADMIN = 'admin', 'Admin'
        FARMER = 'farmer','Farmer'
        BUYER = 'buyer', 'Buyer'
    
    role = models.CharField(max_length=20, choices = Role.choices, default = 'farmer')
