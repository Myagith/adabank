from django.urls import path
from .views import InvoiceListView, InvoiceCreateView, InvoicePDFView

urlpatterns = [
    path('', InvoiceListView.as_view(), name='invoices_list'),
    path('create/', InvoiceCreateView.as_view(), name='invoices_create'),
    path('export/pdf/', InvoicePDFView.as_view(), name='invoices_pdf'),
]