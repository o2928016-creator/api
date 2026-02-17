from django.db import models

class Phone(models.Model):
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='phones/')

    def __str__(self):
        return f"{self.brand} {self.name}"
