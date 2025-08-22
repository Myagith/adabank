from django import forms
from .models import Account


class AccountForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ["customer", "account_number", "account_type", "balance"]


class CloseAccountForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ["status"]

    def clean_status(self):
        status = self.cleaned_data["status"]
        if status != Account.CLOSED:
            raise forms.ValidationError("Status must be CLOSED to close the account")
        return status