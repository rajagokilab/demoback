# payments/admin.py
from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("user", "bike", "amount", "method", "status", "timestamp")
    list_filter = ("method", "status", "timestamp")
    search_fields = ("user__username", "bike__model")
