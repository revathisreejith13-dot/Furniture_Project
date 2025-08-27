from django.db import models

# Create your models here.
class CategoryDb(models.Model):
    Category_Name=models.CharField(max_length=100,null=True,blank=True)
    Category_type=models.CharField(max_length=100,null=True,blank=True)
    Price=models.IntegerField(null=True,blank=True)
    Image=models.ImageField(upload_to="Furniture_images",null=True,blank=True)
    Description = models.CharField(max_length=100, null=True, blank=True)
class ProductDb(models.Model):
    Category_Name=models.CharField(max_length=100,null=True,blank=True)
    Product_Name=models.CharField(max_length=100,null=True,blank=True)
    Price=models.IntegerField(null=True,blank=True)
    Image=models.ImageField(upload_to="Product_images",null=True,blank=True)
    Description=models.CharField(max_length=100, null=True, blank=True)
