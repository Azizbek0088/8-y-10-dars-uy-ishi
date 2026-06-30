from django.db import models

from django.db import models
from django.contrib.auth.models import User

class CarCreatedCountry(models.Model):
    name = models.CharField(max_length=255, default="Uzbekistan")
    address = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.name


class CarBrand(models.Model):
    name = models.CharField(max_length=255, unique=True)
    country = models.CharField(max_length=300)

    def __str__(self):
        return self.name

class Car(models.Model):
    model_name = models.CharField(max_length=255, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    color = models.TextField()
    year = models.DateField(auto_now_add=True)
    brand = models.ForeignKey(CarBrand, on_delete=models.CASCADE)
    created_country = models.ForeignKey(CarCreatedCountry, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.model_name

class Comment(models.Model):
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.text
