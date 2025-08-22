from django import forms
from .models import Customer


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ["bank", "first_name", "last_name", "email", "customer_number"]