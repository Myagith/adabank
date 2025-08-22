from django.db import models
from banks.models import Bank


class Customer(models.Model):
    bank = models.ForeignKey(Bank, on_delete=models.CASCADE, related_name='customers')
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    customer_number = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["last_name", "first_name"]

    def __str__(self) -> str:
        return f"{self.last_name} {self.first_name}"
