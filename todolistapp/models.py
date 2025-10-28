from django.db import models
from django.contrib.auth.models import User

class Myuser(models.Model):
    username=models.CharField(max_length=200)
    age=models.IntegerField()
    password=models.CharField(max_length=200)
