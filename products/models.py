from django.db import models

# Create your models here.
class Product(models.Model):
    product_name = models.CharField(max_length=150)
    image = models.ImageField(upload_to='products/')
    description = models.TextField()
    TYPE_PRODUCTS = (
        ("Meat", "Meat"),
        ("Bread", "Bread"),
        ("Drinkings", "Drinkings"),
        ("Oil", "Oil"),
        ("Chocolate", "Chocolate")
    )
    type_blog = models.CharField(max_length=150, choices=TYPE_PRODUCTS, default="Meat")
    created_at = models.DateTimeField(auto_now_add=True)  
    def __str__(self):
        return self.product_name
