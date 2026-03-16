from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from MasterApps.vendor.models import Vendor


class TestVendorAPI(APITestCase):

    def test_create_vendor(self):

        url = "/api/vendors/"

        data = {
            "name": "Google",
            "code": "GCP01",
            "description": "Cloud Vendor"
        }

        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        def test_list_vendors(self):

            Vendor.objects.create(name="AWS", code="AWS01")

            response = self.client.get("/api/vendors/")

            self.assertEqual(response.status_code, 200)
            self.assertEqual(len(response.data), 1)
        def test_filter_products_by_vendor(self):

            response = self.client.get("/api/products/?vendor_id=1")

            self.assertEqual(response.status_code, 200)