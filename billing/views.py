from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from dashboard.views import SessionRequiredMixin
from .models import Invoice
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from io import BytesIO
from coris_bank.email_utils import send_invoice_email


class InvoiceListView(SessionRequiredMixin, ListView):
    model = Invoice
    template_name = 'billing/list.html'
    context_object_name = 'invoices'


class InvoiceCreateView(SessionRequiredMixin, CreateView):
    model = Invoice
    fields = ["customer", "number", "amount"]
    template_name = 'billing/form.html'
    success_url = reverse_lazy('invoices_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        invoice: Invoice = self.object
        # generate a small PDF
        buffer = BytesIO()
        p = canvas.Canvas(buffer)
        p.drawString(100, 800, f"Invoice {invoice.number}")
        p.drawString(100, 780, f"Customer: {invoice.customer}")
        p.drawString(100, 760, f"Amount: {invoice.amount}")
        p.showPage()
        p.save()
        pdf = buffer.getvalue()
        buffer.close()
        # email to customer
        send_invoice_email(invoice.customer.email, f"Invoice {invoice.number}", "Veuillez trouver votre facture ci-jointe.", pdf, f"invoice-{invoice.number}.pdf")
        invoice.email_sent = True
        invoice.save(update_fields=["email_sent"])
        return response


class InvoicePDFView(SessionRequiredMixin, ListView):
    model = Invoice
    template_name = 'billing/list.html'

    def get(self, request, *args, **kwargs):
        invoices = Invoice.objects.all()
        buffer = BytesIO()
        p = canvas.Canvas(buffer)
        y = 800
        p.drawString(100, y, "Invoices Summary")
        y -= 30
        for inv in invoices:
            p.drawString(100, y, f"{inv.number} - {inv.customer} - {inv.amount}")
            y -= 20
            if y < 100:
                p.showPage()
                y = 800
        p.save()
        pdf = buffer.getvalue()
        buffer.close()
        resp = HttpResponse(pdf, content_type='application/pdf')
        resp['Content-Disposition'] = 'attachment; filename="invoices.pdf"'
        return resp
