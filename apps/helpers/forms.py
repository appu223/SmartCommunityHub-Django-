from django import forms
from .models import Helper

class HelperForm(forms.ModelForm):
    class Meta:
        model = Helper
        fields = ['name', 'profession', 'phone', 'photo']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'profession': forms.Select(attrs={'class': 'form-select'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
        }