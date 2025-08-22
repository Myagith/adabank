from django.urls import path
from .views import CustomerListView, CustomerCreateView, CustomerUpdateView, CustomerDeleteView, CustomersByBankView

urlpatterns = [
    path('', CustomerListView.as_view(), name='customers_list'),
    path('create/', CustomerCreateView.as_view(), name='customers_create'),
    path('<int:pk>/edit/', CustomerUpdateView.as_view(), name='customers_update'),
    path('<int:pk>/delete/', CustomerDeleteView.as_view(), name='customers_delete'),
    path('bank/<int:bank_id>/', CustomersByBankView.as_view(), name='customers_by_bank'),
]