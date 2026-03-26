from django.db import models


class Clothes(models.Model):
    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=80)
    size = models.CharField(max_length=30)
    color = models.CharField(max_length=40)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    material = models.CharField(max_length=120)
    stock = models.PositiveIntegerField(default=0)
    image_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.brand} {self.name}"
