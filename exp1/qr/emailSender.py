from django.core.mail import EmailMessage
import os
from django.conf import settings

def send_qr_email(to_email, entry, bill_data):
    subject = "Your Order Details & QR Code"
    
    # 🧾 Compose bill summary
    bill_summary = f"""
        🧾 INVOICE

        Thank you for your order!

        ────────────────────────────────────
        👤 Customer Details
        Name       : {bill_data['Customer_Name']}

        📦 Order Details
        Quantity    : {bill_data['Quantity']}
        Subtotal    : ₹{bill_data['Total_Price']}
        Discount    : ₹{bill_data['Discount']}
        GST         : ₹{bill_data['GST']}

        📎 QR Code attached for reference.
        ────────────────────────────────────

        For any queries, feel free to contact us.
        Thank you for shopping with us!
        """

    email = EmailMessage(subject, bill_summary, settings.EMAIL_HOST_USER, [to_email])

    # 📎 Attach QR image
    qr_path = os.path.join(settings.MEDIA_ROOT, entry.img_link.name)
    email.attach_file(qr_path)

    email.send()