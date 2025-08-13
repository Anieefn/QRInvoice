from django.core.mail import EmailMessage
import os
from django.conf import settings

def send_qr_email(to_email, entry):
    subject = "Your QR Code"
    body = "Thank you! Attached is your QR code."

    email = EmailMessage(subject, body, settings.EMAIL_HOST_USER, [to_email])

    # Attach QR image
    qr_path = os.path.join(settings.MEDIA_ROOT, entry.img_link.name)
    email.attach_file(qr_path)

    email.send()