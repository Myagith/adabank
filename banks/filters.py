import django_filters
from .models import Bank


class BankFilter(django_filters.FilterSet):
    class Meta:
        model = Bank
        fields = {
            "country": ["exact", "icontains"],
            "city": ["exact", "icontains"],
            "name": ["icontains"],
        }