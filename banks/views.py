from django.db.models import Count
from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, View
from dashboard.views import SessionRequiredMixin
from .models import Bank
from .forms import BankForm
from .filters import BankFilter
from coris_bank.email_utils import send_welcome_email
from coris_bank.export_utils import export_queryset_to_xlsx


class BankListView(SessionRequiredMixin, ListView):
    model = Bank
    template_name = 'banks/list.html'
    context_object_name = 'banks'
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset()
        self.filterset = BankFilter(self.request.GET or None, queryset=qs)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter'] = self.filterset
        return ctx

    def render_to_response(self, context, **response_kwargs):
        if self.request.GET.get('export') == 'xlsx':
            qs = context['object_list']
            return export_queryset_to_xlsx(
                qs,
                headers=["Name", "Country", "City", "Email"],
                row_builder=lambda b: [b.name, b.country, b.city, b.email or ""],
                filename='banks.xlsx'
            )
        return super().render_to_response(context, **response_kwargs)


class BankTop15View(SessionRequiredMixin, ListView):
    model = Bank
    template_name = 'banks/top15.html'
    context_object_name = 'banks'

    def get_queryset(self):
        return Bank.objects.annotate(num_customers=Count('customers')).order_by('-num_customers')[:15]


class BankCreateView(SessionRequiredMixin, CreateView):
    model = Bank
    form_class = BankForm
    template_name = 'banks/form.html'
    success_url = reverse_lazy('banks_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        bank: Bank = self.object
        if bank.email:
            send_welcome_email(bank.email, 'Bienvenue sur Coris Bank', f"Bienvenue {bank.name}!")
        return response


class BankUpdateView(SessionRequiredMixin, UpdateView):
    model = Bank
    form_class = BankForm
    template_name = 'banks/form.html'
    success_url = reverse_lazy('banks_list')


class BankDeleteView(SessionRequiredMixin, DeleteView):
    model = Bank
    template_name = 'banks/confirm_delete.html'
    success_url = reverse_lazy('banks_list')
