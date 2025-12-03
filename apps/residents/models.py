from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    # Link to standard Django User
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # Extra fields
    phone = models.CharField(max_length=15, blank=True)
    block_no = models.CharField(max_length=10) # e.g., 'Block A'
    flat_no = models.CharField(max_length=10)
    profile_pic = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.block_no}/{self.flat_no}"