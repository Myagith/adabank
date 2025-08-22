from django.contrib import admin
from .models import Customer

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("customer_number", "last_name", "first_name", "email", "bank", "created_at")
    search_fields = ("customer_number", "last_name", "first_name", "email")
    list_filter = ("bank",)
