from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from MasterApps.certification.models import Certification


class TestcertificationAPI(APITestCase):

    def test_create_certification(self):

        url = "/api/certifications/"

        data = {
            "name": "Google python certification",
            "code": "GP1",
            "description": "Cloud certification"
        }

        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_list_certifications(self):

        Certification.objects.create(name="JavaScript certification", code="JSC1")

        response = self.client.get("/api/certifications/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
    def test_filter_products_by_certification(self):

        response = self.client.get("/api/products/?certification_id=5")

        self.assertEqual(response.status_code, 200)