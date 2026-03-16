from django.test import TestCase
from MasterApps.vendor.models import Vendor
from MasterApps.product.models import Product
from MappingApps.vendor_product_mapping.models import VendorProductMapping
from MappingApps.vendor_product_mapping.serializers import VendorProductMappingSerializer


class TestVendorProductMapping(TestCase):

    def setUp(self):

        self.vendor = Vendor.objects.create(
            name="Logicmojo",
            code="LM"
        )

        self.product = Product.objects.create(
            name="Software Training",
            code="ST"
        )

    def test_create_mapping(self):

        data = {
            "vendor": self.vendor.id,
            "product": self.product.id,
            "primary_mapping": True
        }

        serializer = VendorProductMappingSerializer(data=data)

        self.assertTrue(serializer.is_valid())