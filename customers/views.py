from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from dashboard.views import SessionRequiredMixin
from .models import Customer
from .forms import CustomerForm
from .filters import CustomerFilter
from banks.models import Bank
from coris_bank.email_utils import send_welcome_email


class CustomerListView(SessionRequiredMixin, ListView):
    model = Customer
    template_name = 'customers/list.html'
    context_object_name = 'customers'

    def get_queryset(self):
        qs = super().get_queryset().select_related('bank')
        self.filterset = CustomerFilter(self.request.GET or None, queryset=qs)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter'] = self.filterset
        return ctx


class CustomersByBankView(SessionRequiredMixin, ListView):
    model = Customer
    template_name = 'customers/by_bank.html'
    context_object_name = 'customers'

    def get_queryset(self):
        bank = get_object_or_404(Bank, pk=self.kwargs['bank_id'])
        self.bank = bank
        return Customer.objects.filter(bank=bank)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['bank'] = self.bank
        return ctx


class CustomerCreateView(SessionRequiredMixin, CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'customers/form.html'
    success_url = reverse_lazy('customers_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        if self.object.email:
            send_welcome_email(self.object.email, 'Bienvenue chez Coris Bank', f"Bienvenue {self.object.first_name} {self.object.last_name}!")
        return response


class CustomerUpdateView(SessionRequiredMixin, UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'customers/form.html'
    success_url = reverse_lazy('customers_list')


class CustomerDeleteView(SessionRequiredMixin, DeleteView):
    model = Customer
    template_name = 'customers/confirm_delete.html'
    success_url = reverse_lazy('customers_list')
