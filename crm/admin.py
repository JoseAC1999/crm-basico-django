from django.contrib import admin

from .models import Client, Company, Interaction


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "industry", "website")
    search_fields = ("name", "industry")


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "company", "status")
    list_filter = ("status", "company")
    search_fields = ("first_name", "last_name", "email", "company__name")
    filter_horizontal = ("sales_representatives",)


@admin.register(Interaction)
class InteractionAdmin(admin.ModelAdmin):
    list_display = ("subject", "client", "interaction_type", "interaction_date", "follow_up_date")
    list_filter = ("interaction_type",)
    search_fields = ("subject", "client__first_name", "client__last_name", "client__email")
