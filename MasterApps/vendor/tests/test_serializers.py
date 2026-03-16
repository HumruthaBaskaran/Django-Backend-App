from django.test import TestCase
from MasterApps.vendor.models import Vendor
from MasterApps.vendor.serializers import VendorSerializer


class TestVendorSerializer(TestCase):

    def test_create_vendor(self):

        data = {
            "name": "AWS",
            "code": "AWS001",
            "description": "Cloud Vendor"
        }

        serializer = VendorSerializer(data=data)

        self.assertTrue(serializer.is_valid())

        vendor = serializer.save()

        self.assertEqual(vendor.name, "AWS")
        self.assertEqual(vendor.code, "AWS001")
    
    def test_vendor_code_unique(self):

        Vendor.objects.create(
            name="AWS",
            code="AWS001",
            description="Cloud"
        )

        data = {
            "name": "Duplicate",
            "code": "AWS001",
            "description": "Test"
        }

        serializer = VendorSerializer(data=data)

        self.assertFalse(serializer.is_valid())