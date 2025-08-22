from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse, HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views import View
from django.utils.decorators import method_decorator
from django.middleware.csrf import get_token
from banks.models import Bank
from customers.models import Customer
from accounts.models import Account
from transactions.models import Transaction
from django.db.models.functions import TruncMonth
from django.db.models import Count, Sum


class SessionRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            request.session['next'] = request.get_full_path()
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)


class UserLoginView(View):
    template_name = 'auth/login.html'

    def get(self, request):
        get_token(request)
        return render(request, self.template_name)

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            next_url = request.session.pop('next', None) or reverse('dashboard_home')
            return redirect(next_url)
        return render(request, self.template_name, {"error": "Identifiants invalides"})


class UserLogoutView(View):
    def post(self, request):
        logout(request)
        return redirect('login')

    def get(self, request):
        return self.post(request)


class DashboardHomeView(SessionRequiredMixin, View):
    template_name = 'dashboard/home.html'

    def get(self, request):
        stats = {
            "banks": Bank.objects.count(),
            "customers": Customer.objects.count(),
            "accounts": Account.objects.count(),
            "transactions": Transaction.objects.count(),
        }
        return render(request, self.template_name, {"stats": stats})


class ChartDataView(SessionRequiredMixin, View):
    def get(self, request):
        monthly = (
            Transaction.objects
            .annotate(month=TruncMonth('created_at'))
            .values('month')
            .annotate(count=Count('id'), volume=Sum('amount'))
            .order_by('month')
        )
        labels = [m['month'].strftime('%Y-%m') if m['month'] else '' for m in monthly]
        data_count = [m['count'] for m in monthly]
        data_volume = [float(m['volume'] or 0) for m in monthly]
        data = {
            "labels": labels,
            "datasets": [
                {"label": "Transactions", "data": data_count},
                {"label": "Volume", "data": data_volume},
            ],
        }
        return JsonResponse(data)
