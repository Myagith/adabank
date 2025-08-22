from django.contrib import admin
from .models import Account

@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ("account_number", "customer", "account_type", "balance", "status", "created_at")
    search_fields = ("account_number", "customer__last_name", "customer__first_name")
    list_filter = ("account_type", "status")
