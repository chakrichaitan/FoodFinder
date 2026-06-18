from django.db import models

# Create your models here.
from django.db import models

class Restaurant(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    rating = models.FloatField()
    location=models.CharField(max_length=100)
    cuisine=models.CharField(max_length=100)

def __str__(self):
        return Restaurant
class meta:
      verbose_name='Restaurent'
      verbose_name_plural='Restaurents'