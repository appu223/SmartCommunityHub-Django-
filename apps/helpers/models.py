from django.db import models

class Helper(models.Model):
    PROFESSION_CHOICES = [
        ('Maid', 'Maid'),
        ('Driver', 'Driver'),
        ('Plumber', 'Plumber'),
        ('Electrician', 'Electrician'),
        ('Gardener', 'Gardener'),
        ('Carpenter', 'Carpenter'),
    ]

    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=50, choices=PROFESSION_CHOICES)
    phone = models.CharField(max_length=15)
    photo = models.ImageField(upload_to='helpers/', blank=True, null=True)
    joined_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.profession})"