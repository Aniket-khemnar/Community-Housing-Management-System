from django.db import models
from users.models import CustomUser

class Visitor(models.Model):
    flat_number = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='visitors')
    name = models.CharField(max_length=100)
    purpose = models.CharField(max_length=200)
    entry_time = models.DateTimeField(auto_now_add=True)
    exit_time = models.DateTimeField(null=True, blank=True)
    added_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name='added_visitors')

    def __str__(self):
         return self.name

    @property
    def status(self):
        return "Inside" if not self.exit_time else "Exited"