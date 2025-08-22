from django.urls import path
from .views import (
    AccountListView, AccountsByCustomerView, AccountDetailView,
    AccountCreateView, AccountCloseView
)

urlpatterns = [
    path('', AccountListView.as_view(), name='accounts_list'),
    path('create/', AccountCreateView.as_view(), name='accounts_create'),
    path('customer/<int:customer_id>/', AccountsByCustomerView.as_view(), name='accounts_by_customer'),
    path('<int:pk>/', AccountDetailView.as_view(), name='accounts_detail'),
    path('<int:pk>/close/', AccountCloseView.as_view(), name='accounts_close'),
]