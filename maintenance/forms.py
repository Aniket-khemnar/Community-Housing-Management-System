from django import forms
from .models import MaintenancePayment

MAINTENANCE_RATES = {
    '1BHK': 1000,
    '2BHK': 2000,
    '3BHK': 3000,
}

class MaintenancePaymentForm(forms.ModelForm):
    date_paid = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    class Meta:
        model = MaintenancePayment
        fields = ['month', 'flat_type', 'amount', 'status', 'date_paid'] 

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        
        self.fields['amount'].widget.attrs['readonly'] = True

        #here it auto fills based on flat type
        if user:
            self.user = user
            flat_type = getattr(user, 'flat_type', None)
            if flat_type:
                self.fields['amount'].initial = MAINTENANCE_RATES.get(flat_type, 0)
