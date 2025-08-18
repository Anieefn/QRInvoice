import qrcode
import os
from django.conf import settings

def generate_qr_from_data(data_dict, entry):
    # Format QR content like an invoice
    qr_data = f"""
🧾 INVOICE — Thank you for your order!

───────────────────────────────
Customer Name : {data_dict.get('Customer_Name', 'N/A')}
Quantity      : {data_dict.get('Quantity', 'N/A')}
Unit Price    : ₹{data_dict.get('Unit_Price', 'N/A')}
Subtotal      : ₹{data_dict.get('Total_Price', 'N/A')}
Discount      : ₹{data_dict.get('Discount', 'N/A')}
GST           : ₹{data_dict.get('GST', 'N/A')}
Grand Total   : ₹{data_dict.get('Final_Amount', 'N/A')}
───────────────────────────────
Date          : {data_dict.get('Date', 'DD-MM-YYYY')}
Invoice No    : {data_dict.get('Invoice_No', 'INV0001')}

📎 Scan to view invoice details.
"""

    # Generate QR code
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(qr_data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    # Ensure media folder exists
    media_folder = settings.MEDIA_ROOT
    if not os.path.exists(media_folder):
        os.makedirs(media_folder)

    # Save image
    filename = f"qr_{entry.id}.png"
    media_path = os.path.join(media_folder, filename)
    img.save(media_path)

    # Update model
    entry.img_link.name = filename
    entry.save()

    return os.path.join(settings.MEDIA_URL, filename)