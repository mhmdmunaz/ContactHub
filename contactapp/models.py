from django.db import models

# Create your models here.
class Register(models.Model):
    name=models.CharField(max_length=100)
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

class Contact(models.Model):
    name = models.CharField(max_length=100)
    phonenumber = models.CharField(max_length=15)
    address = models.CharField(max_length=100)
    image = models.FileField(
        upload_to='contacts/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name