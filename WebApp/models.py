from django.db import models

# Create your models here.
class RegisterDb(models.Model):
    Username=models.CharField(max_length=50,null=True,blank=True)
    Password=models.IntegerField(null=True,blank=True)
    Confirm_Password=models.IntegerField(null=True,blank=True)
    Email=models.EmailField(max_length=50,null=True,blank=True)
class ContactDb(models.Model):
    Name=models.CharField(max_length=50,null=True,blank=True)
    Email=models.EmailField(max_length=50,null=True,blank=True)
    Subject=models.CharField(max_length=50,null=True,blank=True)
    Message=models.CharField(max_length=50,null=True,blank=True)
class CartDb(models.Model):
    Username=models.CharField(max_length=50,null=True,blank=True)
    ProductName=models.CharField(max_length=50,null=True,blank=True)
    Quantity=models.IntegerField(null=True,blank=True)
    Price=models.IntegerField(null=True,blank=True)
    TotalPrice=models.IntegerField(null=True,blank=True)
    Prod_Image=models.ImageField(upload_to="cart_Images",null=True,blank=True)
class OrderDb(models.Model):
    First_Name=models.CharField(max_length=50,null=True,blank=True)
    Last_Name=models.CharField(max_length=50,null=True,blank=True)
    Place=models.CharField(max_length=50,null=True,blank=True)
    Address=models.CharField(max_length=50,null=True,blank=True)
    Mobile=models.IntegerField(null=True,blank=True)
    State=models.CharField(max_length=50,null=True,blank=True)
    Pin=models.IntegerField(null=True,blank=True)
    TotalPrice=models.IntegerField(null=True,blank=True)



    