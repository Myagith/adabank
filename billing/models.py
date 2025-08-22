from django.db import models
from customers.models import Customer


class Invoice(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='invoices')
    number = models.CharField(max_length=30, unique=True)
    issue_date = models.DateField(auto_now_add=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    email_sent = models.BooleanField(default=False)

    class Meta:
        ordering = ['-issue_date']

    def __str__(self) -> str:
        return self.number
