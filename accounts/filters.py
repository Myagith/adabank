import django_filters
from .models import Account
from customers.models import Customer


class AccountFilter(django_filters.FilterSet):
    customer = django_filters.ModelChoiceFilter(queryset=Customer.objects.all())
    class Meta:
        model = Account
        fields = {
            "account_number": ["icontains"],
            "account_type": ["exact"],
            "status": ["exact"],
        }