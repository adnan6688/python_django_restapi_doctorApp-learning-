from django.db import models

# Create your models here.


class Patient(models.Model):

    name = models.CharField(max_length=100,unique=True)
    phone = models.CharField(max_length=20)
    age = models.IntegerField()


    def __str__(self):
        return self.name


