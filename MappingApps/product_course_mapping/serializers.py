from rest_framework import serializers
from .models import ProductCourseMapping
from MasterApps.course.models import Course
from MasterApps.product.models import Product


class ProductCourseMappingSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductCourseMapping
        fields = "__all__"

    def validate(self, data):
        product = data.get("product")
        course = data.get("course")

        # duplicate check
        duplicate_qs = ProductCourseMapping.objects.filter(product=product, course=course)

        if self.instance:
            duplicate_qs = duplicate_qs.exclude(id=self.instance.id)
            
        if duplicate_qs.exists():
            raise serializers.ValidationError(
                "This product and course mapping already exists."
            )
        
        primary = data.get("primary_mapping")

        # Primary mapping existance check
        if primary:

            queryset = ProductCourseMapping.objects.filter(
                product=product,
                primary_mapping=True
            )

            if self.instance:
                queryset = queryset.exclude(id=self.instance.id)

            if queryset.exists():
                raise serializers.ValidationError(
                    "Product already has a primary course"
                )

        # Product existence check
        if not Product.objects.filter(id=product.id).exists():
            raise serializers.ValidationError(
                {"Product": "Invalid Product ID"}
            )

        # Course existence check
        if not Course.objects.filter(id=course.id).exists():
            raise serializers.ValidationError(
                {"Course": "Invalid Course ID"}
            )
        return data