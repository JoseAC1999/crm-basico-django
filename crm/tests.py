from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Client, Company, Interaction


class CRMViewsTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="comercial", password="secret12345")
        self.company = Company.objects.create(name="Acme Labs", industry="Tecnologia")
        self.client_object = Client.objects.create(
            first_name="Ana",
            last_name="Ruiz",
            email="ana@example.com",
            company=self.company,
            status=Client.Status.ACTIVE,
            created_by=self.user,
        )
        self.client_object.sales_representatives.add(self.user)
        Interaction.objects.create(
            client=self.client_object,
            account_manager=self.user,
            interaction_type=Interaction.InteractionType.EMAIL,
            subject="Seguimiento inicial",
            notes="Primer contacto con el cliente",
            interaction_date=timezone.now(),
        )

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("crm:dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_search_client_by_company_name(self):
        self.client.login(username="comercial", password="secret12345")
        response = self.client.get(reverse("crm:client-list"), {"q": "Acme"})
        self.assertContains(response, "Ana Ruiz")

    def test_create_client(self):
        self.client.login(username="comercial", password="secret12345")
        response = self.client.post(
            reverse("crm:client-create"),
            {
                "first_name": "Luis",
                "last_name": "Mora",
                "email": "luis@example.com",
                "phone": "123456789",
                "position": "CEO",
                "company": self.company.pk,
                "status": Client.Status.LEAD,
                "sales_representatives": [self.user.pk],
                "notes": "Lead importante",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Client.objects.filter(email="luis@example.com").exists())
