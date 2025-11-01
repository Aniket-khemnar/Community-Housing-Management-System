from django.db import models
from users.models import CustomUser

# Create your models here.
class MaintenancePayment(models.Model):
    STATUS_CHOICES = [
        ('Paid', 'Paid'),
        ('Pending', 'Pending'),
    ]
    MONTH_CHOICES = [
        ('January', 'January'),
        ('February', 'February'),
        ('March', 'March'),
        ('April', 'April'),
        ('May', 'May'),
        ('June', 'June'),
        ('July', 'July'),
        ('August', 'August'),
        ('September', 'September'),
        ('Octomber', 'October'),
        ('November', 'November'),
        ('December', 'December'),
    ]
    FLAT_TYPE_CHOICES = [
        ('1BHK' , '1BHK'),
        ('2BHK' , '2BHK'),
        ('3BHK' , '3BHK'),
    ]

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    month = models.CharField(max_length=20,choices=MONTH_CHOICES)
    flat_type = models.CharField(max_length=50,choices= FLAT_TYPE_CHOICES)
    amount = models.IntegerField()    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    date_paid = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.name} - {self.month} - {self.status}"
