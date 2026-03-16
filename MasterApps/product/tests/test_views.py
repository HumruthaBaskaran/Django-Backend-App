from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from MasterApps.product.models import Product


class TestproductAPI(APITestCase):

    def test_create_product(self):

        url = "/api/products/"

        data = {
            "name": "Google Phone",
            "code": "GPh01",
            "description": "Google product"
        }

        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_list_products(self):

        Product.objects.create(name="Iphone 13", code="I13")

        response = self.client.get("/api/products/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
    def test_filter_products_by_product(self):

        response = self.client.get("/api/products/?product_id=1")

        self.assertEqual(response.status_code, 200)