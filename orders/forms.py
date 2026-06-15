from django import forms
from .models import Order


class OrderInfoForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'status']
        widgets = {
            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom du client (optionnel)'
            }),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
