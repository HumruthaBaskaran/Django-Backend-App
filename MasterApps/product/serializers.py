from rest_framework import serializers

from MappingApps.product_course_mapping.models import ProductCourseMapping
from MasterApps.course.serializers import CourseSerializer
from .models import Product


class ProductSerializer(serializers.ModelSerializer):

    courses = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ["id", "name", "code", "courses"]

    def get_courses(self, obj):

        mappings = ProductCourseMapping.objects.filter(product=obj)

        courses = [m.course for m in mappings]

        return CourseSerializer(courses, many=True).data

    def validate_code(self, value):
        queryset = Product.objects.filter(code=value)
        if self.instance:
                queryset = queryset.exclude(id=self.instance.id)
        if queryset.exists():
            raise serializers.ValidationError("Product with this code already exists")
        return value
    def validate(self, data):

        required_fields = ["name", "code"]

        for field in required_fields:
            if not data.get(field):
                raise serializers.ValidationError(
                    {field: f"{field} is required"}
                )

        return data