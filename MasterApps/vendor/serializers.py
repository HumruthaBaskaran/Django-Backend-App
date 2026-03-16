from rest_framework import serializers

from MappingApps.vendor_product_mapping.models import VendorProductMapping
from MasterApps.product.serializers import ProductSerializer
from .models import Vendor


class VendorSerializer(serializers.ModelSerializer):

    products = serializers.SerializerMethodField()
    class Meta:
        model = Vendor
        fields =["id", "name", "code", "products"]

    def get_products(self, obj):

        mappings = VendorProductMapping.objects.filter(vendor=obj)

        products = [m.product for m in mappings]

        return ProductSerializer(products, many=True).data

    def validate_code(self, value):
        if Vendor.objects.filter(code=value).exists():
            raise serializers.ValidationError("Vendor with this code already exists")
        return value
    def validate(self, data):

        required_fields = ["name", "code"]

        for field in required_fields:
            if not data.get(field):
                raise serializers.ValidationError(
                    {field: f"{field} is required"}
                )

        return data