from django.db import models

class QRCodeEntry(models.Model):
    user_id = models.IntegerField()
    img_link = models.ImageField(upload_to='qr_codes/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"QR for User {self.user_id}"
