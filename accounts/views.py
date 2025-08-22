from django.views.generic import ListView, CreateView, UpdateView, DetailView
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from dashboard.views import SessionRequiredMixin
from .models import Account
from .forms import AccountForm, CloseAccountForm
from .filters import AccountFilter
from customers.models import Customer


class AccountListView(SessionRequiredMixin, ListView):
    model = Account
    template_name = 'accounts/list.html'
    context_object_name = 'accounts'

    def get_queryset(self):
        qs = super().get_queryset().select_related('customer', 'customer__bank')
        self.filterset = AccountFilter(self.request.GET or None, queryset=qs)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter'] = self.filterset
        return ctx


class AccountsByCustomerView(SessionRequiredMixin, ListView):
    model = Account
    template_name = 'accounts/by_customer.html'
    context_object_name = 'accounts'

    def get_queryset(self):
        customer = get_object_or_404(Customer, pk=self.kwargs['customer_id'])
        self.customer = customer
        return Account.objects.filter(customer=customer)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['customer'] = self.customer
        return ctx


class AccountDetailView(SessionRequiredMixin, DetailView):
    model = Account
    template_name = 'accounts/detail.html'
    context_object_name = 'account'


class AccountCreateView(SessionRequiredMixin, CreateView):
    model = Account
    form_class = AccountForm
    template_name = 'accounts/form.html'
    success_url = reverse_lazy('accounts_list')


class AccountCloseView(SessionRequiredMixin, UpdateView):
    model = Account
    form_class = CloseAccountForm
    template_name = 'accounts/close_confirm.html'
    success_url = reverse_lazy('accounts_list')
