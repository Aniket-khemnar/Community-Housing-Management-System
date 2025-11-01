from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('username', 'email', 'flat_number', 'flat_type', 'phone', 'role')
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('flat_type', 'flat_number', 'phone', 'role', 'photo', 'address', 'emergency_contact')}),
    )
