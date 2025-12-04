# store/models.py
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=50) # Misal: Tiket, Jersey, Syal
    def __str__(self): return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=0) # Pakai 0 desimal utk Rupiah
    stock = models.IntegerField()
    image = models.ImageField(upload_to='products/', blank=True, null=True) # Boleh kosong
    description = models.TextField()

    def __str__(self): return self.name