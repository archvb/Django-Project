from django.db import models

class Recipe(models.Model):
    name = models.CharField(max_length=255)
    time_minutes = models.IntegerField()
    price = models.FloatField()

    def __str__(self):
        return self.name


class Ingredient(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name