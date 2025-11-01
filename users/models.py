from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
# Create your models here.
class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('Resident','Resident'),
        ('Guard','Guard'),
    )
    FLAT_CHOICES = [
          ('1BHK', '1BHK'),
          ('2BHK', '2BHK'),
          ('3BHK', '3BHK'),
    ]
    flat_type = models.CharField(max_length=10,choices=FLAT_CHOICES,default='1BHK')
    flat_number = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Resident')
    photo = models.ImageField(upload_to='profile_photos/', null=True, blank=True)
    address = models.CharField(max_length=255, blank=True)
    emergency_contact = models.CharField(max_length=15, blank=True)
    added_by = models.ForeignKey(settings.AUTH_USER_MODEL,null=True,blank=True,on_delete=models.SET_NULL, related_name='added_residents')
    
    
    def __str__(self):
        return self.username

