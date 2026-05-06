from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse


class Company(models.Model):
    name = models.CharField(max_length=120)
    industry = models.CharField(max_length=120, blank=True)
    website = models.URLField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "companies"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("crm:company-list")


class Client(models.Model):
    class Status(models.TextChoices):
        LEAD = "lead", "Lead"
        ACTIVE = "active", "Activo"
        INACTIVE = "inactive", "Inactivo"

    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    position = models.CharField(max_length=120, blank=True)
    company = models.ForeignKey(
        Company,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="clients",
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.LEAD)
    sales_representatives = models.ManyToManyField(User, related_name="managed_clients", blank=True)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_clients",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["last_name", "first_name"]
        unique_together = ("email", "company")

    def __str__(self):
        return f"{self.full_name} ({self.company or 'Sin empresa'})"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def get_absolute_url(self):
        return reverse("crm:client-detail", args=[self.pk])


class Interaction(models.Model):
    class InteractionType(models.TextChoices):
        CALL = "call", "Llamada"
        EMAIL = "email", "Email"
        MEETING = "meeting", "Reunion"
        TASK = "task", "Tarea"
        OTHER = "other", "Otro"

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="interactions")
    account_manager = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="interactions",
    )
    interaction_type = models.CharField(max_length=20, choices=InteractionType.choices)
    subject = models.CharField(max_length=140)
    notes = models.TextField()
    interaction_date = models.DateTimeField()
    follow_up_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-interaction_date", "-created_at"]

    def __str__(self):
        return f"{self.get_interaction_type_display()} - {self.client.full_name}"

    def get_absolute_url(self):
        return reverse("crm:client-detail", args=[self.client_id])
