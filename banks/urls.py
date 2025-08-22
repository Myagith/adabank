from django.urls import path
from .views import (
    BankListView, BankTop15View, BankCreateView, BankUpdateView, BankDeleteView
)

urlpatterns = [
    path('', BankListView.as_view(), name='banks_list'),
    path('top/', BankTop15View.as_view(), name='banks_top15'),
    path('create/', BankCreateView.as_view(), name='banks_create'),
    path('<int:pk>/edit/', BankUpdateView.as_view(), name='banks_update'),
    path('<int:pk>/delete/', BankDeleteView.as_view(), name='banks_delete'),
]