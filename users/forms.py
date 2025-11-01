from django import forms
from django.contrib.auth.forms import UserCreationForm,UserChangeForm,AuthenticationForm
from .models import CustomUser


# Registration form
class CustomUserCreationForm(UserCreationForm):
    ROLE_CHOICES = (
        ('Resident', 'Resident'),
        ('Guard', 'Guard'),
    )

    role = forms.ChoiceField(choices=ROLE_CHOICES, required=True)
    flat_number = forms.CharField(max_length=10, required=False)
    email = forms.EmailField(required=False)
    first_name = forms.CharField(max_length=30, required=False)
    last_name = forms.CharField(max_length=30, required=False)
    phone = forms.CharField(max_length=15, required=False)

    class Meta:
        model = CustomUser
        fields = [
            'username', 'email', 'password1', 'password2',
            'role', 'first_name', 'last_name', 'phone'
        ]

    def clean_role(self):
        role = self.cleaned_data.get('role')
        if role not in ['Resident', 'Guard']:
            raise forms.ValidationError("Invalid role selected.")
        return role            

   #Profile update form 
class CustomUserChangeForm(UserChangeForm):
    password = None  
    class Meta:
        model = CustomUser
        fields = ['email', 'phone', 'flat_number', 'role']

#login form
class CustomUserLoginForm(AuthenticationForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'password']   

class ProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email', 'phone', 'flat_number', 'flat_type']