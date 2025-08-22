import django_filters
from .models import Transaction
from accounts.models import Account


class TransactionFilter(django_filters.FilterSet):
    account = django_filters.ModelChoiceFilter(queryset=Account.objects.all())
    created_at = django_filters.DateFromToRangeFilter()
    amount = django_filters.RangeFilter()

    class Meta:
        model = Transaction
        fields = {
            "type": ["exact"],
        }