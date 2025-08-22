from django.core.mail import send_mail, EmailMessage
from django.conf import settings


def send_welcome_email(to_email: str, subject: str, message: str) -> None:
    if not to_email:
        return
    send_mail(
        subject=subject,
        message=message,
        from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'no-reply@coris-bank.local'),
        recipient_list=[to_email],
        fail_silently=True,
    )


def send_invoice_email(to_email: str, subject: str, message: str, pdf_bytes: bytes, filename: str) -> None:
    if not to_email:
        return
    email = EmailMessage(
        subject=subject,
        body=message,
        from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'no-reply@coris-bank.local'),
        to=[to_email],
    )
    email.attach(filename, pdf_bytes, 'application/pdf')
    try:
        email.send(fail_silently=True)
    except Exception:
        pass