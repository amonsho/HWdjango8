from django.db import models

from django.contrib.auth.models import AbstractUser,AbstractBaseUser

class User(AbstractUser):

    def __str__(self):
        return self.username
    
class Product(models.Model):
    title = models.CharField(max_length=250)
    description = models.CharField(max_length=100)
    price = models.IntegerField()
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.title

