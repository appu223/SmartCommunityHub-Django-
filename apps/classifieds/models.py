from django.db import models
from django.contrib.auth.models import User

class Classified(models.Model):
    CATEGORY_CHOICES = [
        ('Furniture', 'Furniture'),
        ('Electronics', 'Electronics'),
        ('Vehicles', 'Vehicles'),
        ('Books', 'Books'),
        ('Others', 'Others'),
    ]

    seller = models.ForeignKey(User, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    item_image = models.ImageField(upload_to='classifieds/', blank=True, null=True)
    is_sold = models.BooleanField(default=False)
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item_name} - ₹{self.price}"