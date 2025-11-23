from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=200)
    desc = models.TextField()
    image = models.FileField()
    price = models.PositiveSmallIntegerField()


    def __str__(self):
        return self.name
