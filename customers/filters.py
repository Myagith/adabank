import django_filters
from .models import Customer
from banks.models import Bank


class CustomerFilter(django_filters.FilterSet):
    bank = django_filters.ModelChoiceFilter(queryset=Bank.objects.all())
    class Meta:
        model = Customer
        fields = {
            "last_name": ["icontains"],
            "first_name": ["icontains"],
            "email": ["icontains"],
            "customer_number": ["icontains"],
        }