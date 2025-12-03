from django import forms
from .models import Classified

class ClassifiedForm(forms.ModelForm):
    class Meta:
        model = Classified
        fields = ['item_name', 'price', 'category', 'description', 'item_image']
        widgets = {
            'item_name': forms.TextInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'item_image': forms.FileInput(attrs={'class': 'form-control'}),
        }