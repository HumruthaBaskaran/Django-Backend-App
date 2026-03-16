from django.test import TestCase
from MasterApps.product.models import Product
from MasterApps.product.serializers import ProductSerializer


class TestProductSerializer(TestCase):

    def test_create_product(self):

        data = {
            "name": "Android Phone",
            "code": "AP11",
            "description": "Android product"
        }

        serializer = ProductSerializer(data=data)

        self.assertTrue(serializer.is_valid())

        product = serializer.save()

        self.assertEqual(product.name, "Android Phone")
        self.assertEqual(product.code, "AP11")
    
    def test_product_code_unique(self):

        Product.objects.create(
            name="Android Phone",
            code="AP11",
            description="Cloud"
        )

        data = {
            "name": "Duplicate",
            "code": "AP11",
            "description": "Test"
        }

        serializer = ProductSerializer(data=data)

        self.assertFalse(serializer.is_valid())