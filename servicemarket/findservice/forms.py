from django import forms
from .models import *

from django.contrib.auth.forms import UserCreationForm



class RegForm(UserCreationForm):
    ROLE_CHOICE = [
        (User.Role.TECHNICIAN,'Technician'),
        (User.Role.CLIENT,'Client'),
    ]
    user_type = forms.ChoiceField(choices=ROLE_CHOICE)
    class Meta():
        model= User
        fields = ['username','email','password1','password2' ,'user_type']
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'

class TechnicianProfileForm(forms.ModelForm):
    class Meta:
        model = TechnicianProfile
        exclude = ['user']        

class ClintProfileForm(forms.ModelForm):
    class Meta:
        model = ClientProfile
        exclude = ['user']
# class BookingForm(forms.ModelForm):
#     class Meta:
#         model = Booking
#         # We only let the user choose the category, time, and description.
#         # Customer and Status are handled in the background.
#         fields = ['category', 'scheduled_for', 'description']
        
#         widgets = {
#             'scheduled_for': forms.DateTimeInput(attrs={
#                 'type': 'datetime-local',
#                 'class': 'form-control'
#             }),
#             'description': forms.Textarea(attrs={
#                 'rows': 4,
#                 'placeholder': 'Explain what you need fixed...'
#             }),
#         }