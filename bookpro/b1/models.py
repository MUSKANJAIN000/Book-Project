from django.db import models
# Create your models here.
class Book(models.Model):
    title=models.CharField(max_length=25)
    author_name=models.CharField(max_length=25)
    discription=models.CharField(max_length=25)
    price=models.CharField(max_length=10)