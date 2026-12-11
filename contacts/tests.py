
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Contact


class ContactAPITestCase(APITestCase):
    """Tests automatisés de l'API Contacts."""

    def setUp(self):
        self.contact = Contact.objects.create(
            nom="Sow",
            prenom="Aminata",
            email="aminata@example.com",
            telephone="770000000",
            entreprise="Formuloo",
        )

    def test_lister_contacts_v1(self):
        response = self.client.get("/api/v1/contacts/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertNotIn("entreprise", response.data[0])

    def test_lister_contacts_v2(self):
        response = self.client.get("/api/v2/contacts/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertIn("entreprise", response.data[0])
        self.assertIn("date_creation", response.data[0])

    def test_creer_contact(self):
        data = {
            "nom": "Diop",
            "prenom": "Fatou",
            "email": "fatou@example.com",
            "telephone": "771234567",
        }

        response = self.client.post(
            "/api/v1/contacts/",
            data,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Contact.objects.count(), 2)

    def test_consulter_contact(self):
        response = self.client.get(
            f"/api/v1/contacts/{self.contact.id}/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["email"], "aminata@example.com")

    def test_modifier_contact(self):
        data = {
            "nom": "Fall",
            "prenom": "Aminata",
            "email": "aminata@example.com",
            "telephone": "770000000",
        }

        response = self.client.put(
            f"/api/v1/contacts/{self.contact.id}/",
            data,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.contact.refresh_from_db()
        self.assertEqual(self.contact.nom, "Fall")

def test_modifier_partiellement_contact(self):
    response = self.client.patch(
        f"/api/v2/contacts/{self.contact.id}/",
        {"entreprise": "Nouvelle entreprise"},
        format="json",
    )

    self.assertEqual(response.status_code, status.HTTP_200_OK)

    self.contact.refresh_from_db()

    self.assertEqual(
        self.contact.entreprise,
        "Nouvelle entreprise",
    )

    self.assertEqual(response.status_code, status.HTTP_200_OK)

    self.contact.refresh_from_db()
    self.assertEqual(
            self.contact.entreprise,
            "Nouvelle entreprise",
        )

    def test_supprimer_contact(self):
        response = self.client.delete(
            f"/api/v1/contacts/{self.contact.id}/"
        )

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(
            Contact.objects.filter(id=self.contact.id).exists()
        )

    def test_email_unique(self):
        data = {
            "nom": "Ba",
            "prenom": "Moussa",
            "email": "aminata@example.com",
            "telephone": "780000000",
        }

        response = self.client.post(
            "/api/v1/contacts/",
            data,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        self.assertEqual(Contact.objects.count(), 1)
