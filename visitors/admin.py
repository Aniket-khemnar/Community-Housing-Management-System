from django.contrib import admin
from .models import Visitor

@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):
    list_display = ('name', 'flat_number', 'purpose', 'entry_time', 'exit_time', 'added_by')  # ✅ show added_by
    list_filter = ('flat_number', 'added_by') 
    search_fields = ('name', 'purpose', 'flat_number__flat_number', 'added_by__username')  # optional search support

    
    def save_model(self, request, obj, form, change):
        if not obj.added_by:  
            obj.added_by = request.user
        obj.save()
