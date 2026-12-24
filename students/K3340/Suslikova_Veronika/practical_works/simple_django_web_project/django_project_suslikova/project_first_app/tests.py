from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Owner


class OwnerDetailViewTests(TestCase):
    def setUp(self):
        self.owner = Owner.objects.create(
            surname="Алексеев",
            first_name="Александр",
            birth_date=timezone.now(),
        )

    def test_displays_owner_details(self):
        response = self.client.get(
            reverse("owner_detail", kwargs={"owner_id": self.owner.id_owner})
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "owner.html")
        self.assertContains(response, "Алексеев")
        self.assertContains(response, "Александр")
        self.assertContains(response, str(self.owner.id_owner))

    def test_unknown_owner_returns_404(self):
        response = self.client.get(reverse("owner_detail", kwargs={"owner_id": 9999}))

        self.assertEqual(response.status_code, 404)
