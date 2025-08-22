from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from dashboard.views import SessionRequiredMixin
from .models import Transaction
from .forms import TransactionForm
from .filters import TransactionFilter


class TransactionListView(SessionRequiredMixin, ListView):
    model = Transaction
    template_name = 'transactions/list.html'
    context_object_name = 'transactions'

    def get_queryset(self):
        qs = super().get_queryset().select_related('account', 'account__customer')
        self.filterset = TransactionFilter(self.request.GET or None, queryset=qs)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter'] = self.filterset
        return ctx


class TransactionCreateView(SessionRequiredMixin, CreateView):
    model = Transaction
    form_class = TransactionForm
    template_name = 'transactions/form.html'
    success_url = reverse_lazy('transactions_list')
