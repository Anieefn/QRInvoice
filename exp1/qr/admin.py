from django.contrib import admin
from .models import QRCodeEntry,Order

@admin.register(QRCodeEntry)
class QRCodeEntryAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_id', 'img_link')
    readonly_fields = ('img_link',)
admin.site.register(Order)