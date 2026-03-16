from rest_framework import serializers
from .models import VendorProductMapping
from MasterApps.vendor.models import Vendor
from MasterApps.product.models import Product


class VendorProductMappingSerializer(serializers.ModelSerializer):

    class Meta:
        model = VendorProductMapping
        fields = "__all__"
    def validate(self, data):

        vendor = data['vendor']
        product = data['product']

        # duplicate check
        duplicate_qs = VendorProductMapping.objects.filter(
            vendor=vendor,
            product=product
        )

        if self.instance:
            duplicate_qs = duplicate_qs.exclude(id=self.instance.id)

        if duplicate_qs.exists():
            raise serializers.ValidationError(
                "This vendor and product mapping already exists."
            )
        primary = data.get("primary_mapping")

        # Primary mapping existance check
        if primary:

            queryset = VendorProductMapping.objects.filter(
                vendor=vendor,
                primary_mapping=True
            )

            if self.instance:
                queryset = queryset.exclude(id=self.instance.id)

            if queryset.exists():
                raise serializers.ValidationError(
                    "Vendor already has a primary product"
                )
        # Vendor existence check
        if not Vendor.objects.filter(id=vendor.id).exists():
            raise serializers.ValidationError(
                {"vendor": "Invalid vendor ID"}
            )

        # Product existence check
        if not Product.objects.filter(id=product.id).exists():
            raise serializers.ValidationError(
                {"product": "Invalid product ID"}
            )


        return data