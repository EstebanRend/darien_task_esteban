from django.contrib import admin
from .models import Bank, Client, Credit

@admin.register(Bank)
class BankAdmin(admin.ModelAdmin):
    list_display = ("id","name","type")
    search_fields = ("name",)
    list_filter = ("type",)

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("id","full_name","email","person_type","age","bank")
    search_fields = ("full_name","email")
    list_filter = ("person_type","bank")

@admin.register(Credit)
class CreditAdmin(admin.ModelAdmin):
    list_display = ("id","client","credit_type","min_payment","max_payment","term_months","bank","created_at")
    search_fields = ("description","client__full_name")
    list_filter = ("credit_type","bank")
