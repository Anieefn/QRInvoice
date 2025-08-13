import qrcode
import os
from django.conf import settings

def generate_qr_from_data(data_dict, entry):
    qr_data = '\n'.join(f"{key}: {value}" for key, value in data_dict.items())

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