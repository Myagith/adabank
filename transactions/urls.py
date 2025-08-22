from django.urls import path
from .views import TransactionListView, TransactionCreateView

urlpatterns = [
    path('', TransactionListView.as_view(), name='transactions_list'),
    path('create/', TransactionCreateView.as_view(), name='transactions_create'),
]