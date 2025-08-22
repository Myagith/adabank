from django.contrib import admin
from .models import Invoice

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ("number", "customer", "amount", "issue_date", "email_sent")
    search_fields = ("number", "customer__last_name", "customer__first_name")
    list_filter = ("email_sent",)
