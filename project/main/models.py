from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Car(models.Model):
    name = models.CharField(max_length=150)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    updated = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='cars/', blank=True, null=True)


    def __str__(self):
        return self.name


