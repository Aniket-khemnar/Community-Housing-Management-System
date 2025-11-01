from django.db import models
from users.models import CustomUser  

class GuardTask(models.Model):
    guard = models.ForeignKey(
        CustomUser, 
        on_delete=models.CASCADE, 
        limit_choices_to={'role': 'Guard'},
        related_name='tasks'
    )
    title = models.CharField(max_length=100)
    description = models.TextField()
    assigned_date = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.guard.username}"
