from django.db import models

class QRCodeEntry(models.Model):
    user_id = models.IntegerField()
    img_link = models.ImageField(upload_to='qr_codes/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"QR for User {self.user_id}"

class Order(models.Model):
    customer_name = models.CharField(max_length=255, verbose_name="Customer Name")
    quantity = models.PositiveIntegerField(verbose_name="Quantity")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Total Price")
    discount = models.DecimalField(max_digits=6, decimal_places=2, default=0.00, verbose_name="Discount")
    gst = models.DecimalField(max_digits=6, decimal_places=2, default=0.00, verbose_name="GST")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order by {self.customer_name} - ₹{self.total_price}"
