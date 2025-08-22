from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("account", "type", "amount", "created_at")
    search_fields = ("account__account_number",)
    list_filter = ("type",)
