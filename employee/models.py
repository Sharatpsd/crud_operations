from django.db import models

# Create your models here.

class Employee(models.Model):
    name=models.CharField(max_length=100)
    designation=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=15)
    join_date=models.DateField()
