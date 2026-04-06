from django.db import models

class Farmer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Crop(models.Model):
    crop_name = models.CharField(max_length=100)
    season = models.CharField(max_length=100)
    fertilizer = models.TextField()
    irrigation = models.TextField()

    def __str__(self):
        return self.crop_name


class Query(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    question = models.TextField()
    answer = models.TextField(blank=True)

    def __str__(self):
        return self.question