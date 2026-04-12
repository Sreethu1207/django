from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=250)
    price = models.IntegerField()
    description = models.CharField(max_length=250)


class Student(models.Model):  # table name as class name
    name = models.CharField(max_length=200)
    course = models.CharField(max_length=200)
    mark = models.IntegerField()


class Employee(models.Model):
    name = models.CharField(max_length=250)
    position = models.CharField(max_length=250)
    salary = models.IntegerField()


class Login(AbstractUser):  #professional details
    is_user = models.BooleanField(default=False)  #other details are built in


class User(models.Model):
    user = models.OneToOneField(Login, on_delete=models.CASCADE, related_name='user')
    name = models.CharField(max_length=250)
    contact = models.IntegerField()
    address = models.CharField(max_length=350)
    child_name = models.CharField(max_length=200)
    child_gender = models.CharField(max_length=200)


class ProductDetails(models.Model):
    name = models.CharField(max_length=250)
    image = models.FileField(upload_to='uploads/')
